from django.shortcuts import render, redirect, get_object_or_404
from accounts.forms import CustomUserRegister
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout
from .jobseekerform import JobSeekerProfileForm, ProjectForm
from .models import CustomUser,JobSeekerProfile
from .models import Jobs 
from .applyform import applyform
from .models import Application
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import JobForm
from django.http import FileResponse, Http404
from .models import SavedJob, project
from django.db.models import Count, Q
from .utils import match_resume_skills
from .gemini_client import generate_response
from django.http import JsonResponse
import json 
#from .decorators import role_required

def entry_page(request):
    if request.user.is_authenticated:
        if request.user.Role == 'recruiter':
            return redirect('recruiter_dashboard')
        elif request.user.Role == 'Job_seeker':
            
            try:
                JobSeekerProfile.objects.get(user=request.user)
                return redirect('home')
            except JobSeekerProfile.DoesNotExist:
                 return redirect('profile')

    return render(request, 'entry_page.html')

def register(request):
    form = CustomUserRegister() #get request
    if request.method=='POST':
        form = CustomUserRegister(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'registration.html', {'form': form})    

def loginpage(request):
    form = AuthenticationForm()
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            print('login successfull:', user.username, user.Role)
            auth_login(request, user)

            if user.Role == "Recruiter":
                return redirect("recruiter_dashboard")

            elif user.Role == "Job_seeker":

                if JobSeekerProfile.objects.filter(user=user).exists():
                   return redirect("home")
                else:
                   return redirect("profile")

        else:
            form = AuthenticationForm()

    return render(request, "login.html", {"form": form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
    
        return redirect('entry_page')
    return render(request, 'logout.html')

#@role_required('Job_Seeker')
@login_required
def home(request):
    if request.user.Role == 'Recruiter':
        return redirect('recruiter_dashboard')
    profile, created = JobSeekerProfile.objects.get_or_create(
            user = request.user
            )
    profile_skills = [
        skill.strip().lower()
        for skill in profile.skills.split(',') if skill.strip()
    ]
    print('profile_skills:', profile_skills)
    recommended_jobs=[]
    scored_jobs=[]

    for job in Jobs.objects.all():
        job_skills = [
            skill.strip().lower()
            for skill in job.skills.split(',') if skill.strip()
        ]
        matching_skills = set(profile_skills) & set(job_skills)
        print('matching skills:', matching_skills)
        match_count = len(matching_skills)
       
        print('job skills :', job_skills)
       
        if matching_skills:
            recommended_jobs.append(job)
            scored_jobs.append((match_count, job))
        scored_jobs.sort(key=lambda x:x[0], reverse = True)
        print('scored jobs:')
        for score, job in scored_jobs:
            print(job.title, 'matching skills:', matching_skills)
            print('match count:', score)
        recommended_jobs = [job for score, job in scored_jobs]

    latest_jobs = Jobs.objects.order_by('-posted_at')[:5]
    context = {'profile': profile, 'latest_jobs':latest_jobs,'recommended_jobs':recommended_jobs}
   
    return render(request, 'home.html',context )

@login_required
def  profile(request):
    try:
        profile = JobSeekerProfile.objects.get(user = request.user) #if user already log's in
        #form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
    except  JobSeekerProfile.DoesNotExist :
        profile = None
    if request.method == 'GET':
        if profile:
            form = JobSeekerProfileForm(instance=profile)
        else:
            form = JobSeekerProfileForm()
        return render(request, 'profile.html', {'form':form})
    if request.method == 'POST':
        if profile:
            form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
        else:
            form = JobSeekerProfileForm(request.POST, request.FILES)
        if form.is_valid():
            #to create profile object
            #this all this used to create new profile
            #profile = form.save(commit = False)
            #profile.user = request.user #one to one relationship

            if profile:
                form.save()
            else:
                profile = form.save(commit = False)
                profile.user = request.user
                profile.save()
            if request.user.Role == 'Recruiter':
                return redirect('recruiter_dashboard')
            else:
                   return redirect('home')
        else:
            return render(request,'profile.html', {'form': form} )
    #return render(request,'profile.html', {'form': form} ) 

def job_details(request, job_id):
   
    selected_job = Jobs.objects.get(id = job_id)
    has_applied = False 
    matched_skills = []
    missing_skill = []
    match_count = 0
    match_percentage = 0
    
    if request.user.is_authenticated and request.user.Role == 'Job_seeker':
       
        profile = JobSeekerProfile.objects.filter(
        user=request.user
    ).first() #first returns the first matching profile
        
        if profile and profile.resume and selected_job.required_skills:

            matched_skills, missing_skill, match_count, match_percentage = match_resume_skills(
            profile.resume.path,
            selected_job.required_skills
        )
    if request.user.is_authenticated:
        has_applied = Application.objects.filter(user = request.user, job = selected_job).exists()
    context = {'selected_job':selected_job, 'has_applied':has_applied, 'matched_skills': matched_skills,'missing_skill':missing_skill,'match_count':match_count, 'match_percentage':match_percentage}

    return render(request, 'job_details.html', context)

def jobs(request):
    #if request.method == 'GET':
    jobs = Jobs.objects.filter(job_type='Full-time')
    title = request.GET.get('title')
    Company = request.GET.get('Company')
    location = request.GET.get('location')
    if title:
        jobs = jobs.filter(title__icontains = title) #icontains treats upppercase and lowercase same 
    if Company:
        jobs = jobs.filter(Company__icontains = Company) #a query set doesn't have objects manager -- object belongs to model 
    if location:
        jobs = jobs.filter(location__icontains = location)       

    context = {'jobs': jobs, 'title':title}
    return render(request, 'jobs.html', context) 
   
#@role_required('Job_seeker')
def apply(request, job_id):
    job = get_object_or_404(Jobs, id = job_id)
    user = request.user
    if request.method == 'POST':
        apply_form = applyform(request.POST, request.FILES)
        if apply_form.is_valid():
            if Application.objects.filter(user = user, job = job).exists():
              print('Duplicate branch reached')
              messages.info(request, f'You have already applied for { job.title}.')
              return redirect('jobs')
            
               #to create apploication object without  saving to db
            application = apply_form.save(commit = False)
    #assign user and job to the application object-->using dot. notation
            application.user = user
            application.job = job
            application.status = 'Applied'
            application.save()
            apply_form.save_m2m()
            return redirect('jobs')
    else:
        apply_form = applyform()   
    return render(request, 'apply.html', {'apply_form':apply_form, 'job':job })
#@role_required
def My_Application(request):
    user = request.user
    application = Application.objects.filter(user = user)
    context = {"application":application}
    return render(request, 'my_application.html', context)
    
#@role_required('Recruiter')
def update_application_status(request, appl_id):
    application = get_object_or_404(
        Application,
        id = appl_id,
        job__recruiter = request.user
    )
    if request.method == 'POST':
        status = request.POST.get('status')
        valid_statues=[
            choice[0] for choice in Application.STATUS_CHOICES
        ]
        if status in valid_statues:
            application.status = status
            application.save(update_fields=['status'])
            messages.success(request,'Application status updated successfully.')
        else:
            messages.error(request,'Invalid application status.')
        return redirect('recruiter_application')    
#@role_required('Recruiter')
def recruiter_application(request):
    application = Application.objects.filter(job__recruiter = request.user)

    context = {
        'application':application
    }
    return render(request,'recruiter_application.html', context)
#@role_required('Recruiter')
@login_required
def job_applications(request, job_id):
   

    applications = Application.objects.filter(job_id= job_id, job__recruiter= request.user )
    context = {'applications':applications}
    return render(request, 'recruiter_application.html',context)
#@role_required('Recruiter')
@login_required
def post_job(request):
    if request.user.Role != 'Recruiter':
        return redirect('home')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit = False)
            job.recruiter = request.user
            job.save()
            messages.success(request, 'job posted successfully')
            return redirect('recruiter_dashboard')
    else:
        form = JobForm()
    return render(request, 'post_job.html', {'form':form})   
 
#@role_required('Recruiter')
@login_required
def recruiter_dashboard(request):
    print("Logged in:", request.user.is_authenticated)
    print("Role:", request.user.Role)
    if request.user.Role != 'Recruiter':
        return redirect('home')
    
    recruiter_jobs = Jobs.objects.filter(recruiter=request.user).annotate( #adds a calculate value to each object in a query set
    total_applications=Count('application'),
    shortlisted_applications=Count(
        'application',
        filter=Q(application__status='Shortlisted')
    ),
    rejected_applications=Count(
        'application',
        filter=Q(application__status='Rejected')
    )
)
    application_stats = Application.objects.filter(
    job__recruiter=request.user
).aggregate( #to calculate over statistics  and returns as a dict
    total_applications=Count('id'), # to count applications
    shortlisted_applications=Count(
        'id', filter=Q(status='Shortlisted') #Q for conditional count 
    ),
    rejected_applications=Count(
        'id', filter=Q(status='Rejected')
    )
)
    
    context = {'recruiter_jobs':recruiter_jobs, 'application_stats':application_stats}
    return render(request, 'recruiter_dashboard.html',context)

#@role_required('Recruiter')
def delete_post(request, id):
    if request.user.Role != 'Recruiter':
        return redirect('home')
    #if request.method == 'POST':
    job = Jobs.objects.get(id=id, recruiter= request.user)
    if request.method == 'POST':
        job.delete()
        return redirect('recruiter_dashboard')
    return render(request, 'delete_post.html', {"job":job})

#@role_required('Recruiter')
@login_required
def edit_job(request, id):
    if request.user.Role != 'Recruiter':
            return redirect('home')
    job = Jobs.objects.get(id=id, recruiter= request.user)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job) #getting already saved jobs posts
        if form.is_valid():
            form.save()
            return redirect('recruiter_dashboard')
    else:
        form = JobForm(instance=job)
        return render(request, 'edit_job.html',{'form':form})
    
#@role_required('Recruiter')
@login_required
def view_resume(request, appl_id):
    application = get_object_or_404(
        Application,
        id = appl_id,
        job__recruiter=request.user
    )
    if not Application.Resume:
        raise Http404('Resume not found')
    return FileResponse(
        application.Resume.open('rb'),
        content_type='application/pdf'

    )
#@role_required
@login_required 
def saved_jobs(request):
    if request.user.Role != 'Job_seeker':
                return redirect('recruiter_dashboard')
    job_seeker = JobSeekerProfile.objects.get(user = request.user) 
    #job = Jobs.objects.get(id=job_id)
    saved_jobs = SavedJob.objects.filter(jobseeker=job_seeker)
    return render(request, 'saved_jobs.html', {'saved_jobs':saved_jobs})
    #return redirect('saved_jobs')

#@role_required
@login_required
def save_job(request, job_id):
    if request.user.Role != 'Job_seeker':
        return redirect('recruiter_dashboard')
    job_seeker = JobSeekerProfile.objects.get(user = request.user) 
    job = Jobs.objects.get(id=job_id)
    SavedJob.objects.get_or_create(jobseeker=job_seeker, job=job)
    return redirect('saved_jobs') 

#@role_required
@login_required
def remove_bookmark(request, saved_job_id):
    job_seeker = JobSeekerProfile.objects.get(user = request.user) 
        #job = Jobs.objects.get(id=job_id)
    saved_job = SavedJob.objects.get(id = saved_job_id, jobseeker=job_seeker)
    saved_job.delete()
    return redirect('saved_jobs')
        #return redirect('saved_jobs')

# Create your views here.
#@role_required
def projects(request):
    profile = JobSeekerProfile.objects.get(user=request.user)
    projects = project.objects.filter(profile=profile)

    return render(request, 'projects.html', {
        'projects': projects
    })


# Add project
#@role_required
def add_project(request):
    profile = JobSeekerProfile.objects.get(user=request.user)

    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)

        if form.is_valid():
            title = form.cleaned_data['title'].strip()
            title = form.cleaned_data['title'].strip()

            if project.objects.filter(
               profile=profile,
               title__iexact=title #prevents duplcations when the captalization differs (means it doesnt allow to save)
               ).exists():
               form.add_error('title', 'This project already exists.')

    
            project_obj = form.save(commit=False)
            project_obj.profile = profile
            project_obj.save()
            return redirect('projects')
    else:
        form = ProjectForm()

    return render(request, 'add_project.html', {'form': form})


# Edit project
#@role_required
def edit_project(request, project_id):
    profile = JobSeekerProfile.objects.get(user=request.user)
    project_obj = get_object_or_404(
        project, id=project_id, profile=profile
    )

    if request.method == 'POST':
        form = ProjectForm(
            request.POST,
            request.FILES,
            instance=project_obj
        )

        if form.is_valid(): #form validation
            form.save()
            return redirect('projects')
    else:
        form = ProjectForm(instance=project_obj) #to get existing details which we kept before

    return render(request, 'add_project.html', {'form': form})


# Delete project
#@role_required
def delete_project(request, project_id):
    profile = JobSeekerProfile.objects.get(user=request.user)
    project_obj = get_object_or_404(
        project, id=project_id, profile=profile
    )

    if request.method == 'POST':
        project_obj.delete()

    return redirect('projects')
#@role_required
def my_activity(request):
    return render(request, 'my_activity.html')

def internships(request):
    internships = Jobs.objects.filter(job_type='Internship')
    title = request.GET.get('title')
    Company = request.GET.get('Company')
    location = request.GET.get('location')
    if title:
            internships = internships.filter(title__icontains = title) #icontains treats upppercase and lowercase same 
    if Company:
            internships = internships.filter(Company__icontains = Company) #a query set doesn't have objects manager -- object belongs to model 
    if location:
            internships = internships.filter(location__icontains = location)       
    
    context = {'internships': internships, 'title':title}
    return render(request, 'Internship.html', context) 
 
#@role_required
def ai_recommendations(request):
    #if request.user.Role.strip().lower() != 'job_seeker':
       #return redirect('home')

    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.Role.strip().lower() != 'job_seeker':
           return redirect('home')

    #if request.user.Role != 'job_seeker':
       # messages.warning(request, 'your account is not registered as a job seeker')
        #return redirect('home')

    try:
        profile = request.user.jobseekerprofile
    except JobSeekerProfile.DoesNotExist:
        messages.warning(request, "Please complete your Job Seeker profile.")
        return redirect('profile')

    if not profile.resume:
        messages.warning(
            request,
            "Please upload your resume to receive personalized job recommendations."
        )
        return redirect('profile')

    jobs = Jobs.objects.all()

    recommended_jobs = []

    for job in jobs:

        if job.required_skills:

            matched_skills, missing_skills, match_count, match_percentage = match_resume_skills(
                profile.resume.path,
                job.required_skills
            )

            recommended_jobs.append({
                'job': job,
                'matched_skills': matched_skills,
                'missing_skills': missing_skills,
                'match_count': match_count,
                'match_percentage': match_percentage,
                'application_deadline': job.application_deadline
            })

    recommended_jobs = sorted(
        recommended_jobs,
        key=lambda x: x['match_percentage'],
        reverse=True
    )

    recommended_jobs = recommended_jobs[:5]
    common_missing_skills = {} #new dict
    for job in recommended_jobs:
        for skill in job['missing_skills']:

            if skill in common_missing_skills:
                common_missing_skills[skill] += 1 #dict key value pair
            else:
                common_missing_skills[skill] = 1

    ai_guidance = ""

    if recommended_jobs:

        prompt = "Based on these job recommendations, provide practical application guidance to the candidate. Do not invent job details or deadlines.\n\n"

        for item in recommended_jobs:
            job = item['job']

            prompt += f"""
            Job Title: {job.title}
            Company: {job.Company}
            Matched Skills: {item['matched_skills']}
            Missing Skills: {item['missing_skills']}
            Match Percentage: {item['match_percentage']}%
            Deadline: {job.application_deadline}
            """
            prompt += f"""
            Common missing skills across the top five recommended jobs:
            {common_missing_skills}

            Identify the most frequently missing skills and explain which skills the candidate should prioritize learning.
            Which skills the candidate should prioritize learning.
            2. Why these skills are important for the recommended roles.
            3. How the candidate can improve their resume.
            4. Practical steps to prepare for these jobs.
           """
        try:
            ai_guidance = generate_response(prompt)

        except Exception as e:
            print("Gemini API Error:", e)
            ai_guidance = (
               "AI career guidance is temporarily unavailable. "
               "Your job recommendations are still available. "
               "Please try again later."
        )
        context = {
                'recommended_jobs': recommended_jobs,
                'ai_guidance': ai_guidance
            }
        
        return render(request, 'ai_recommendations.html', context)   
'''
        ai_guidance = generate_response(prompt)

    context = {
        'recommended_jobs': recommended_jobs,
        'ai_guidance': ai_guidance,
        'common_missing_skills':common_missing_skills,
    }

    return render(request, 'ai_recommendations.html', context)'''

def career_chatbot(request):
    if request.method != 'POST':
        return JsonResponse(
            {'error': 'only POST request are allowed.'},
        
        status = 405
        )
#to convert json key value pair to python dict format we use python built in JSON -(json module helps us work with json data)
    import json 
    try:
     data = json.loads(request.body) #json.loads - converts json STRING into PYTHON OBJECTS(ex- dict)
    except json.JSONDecodeError:
      return JsonResponse(
          {'error':'invalid json response'},
      )  
    
    message = data.get('message','').strip() #why to convert becoz we want to work with the user's ,essage using normal python operations rather than manually 
    #proccessing raw JSON data 
    if not message:
        return JsonResponse(
            {'error': 'message cannot be empty.'},
            status = 400
        )

    prompt = f""" #instructions about the chatbot's role

   You should help users with career guidance, resume improvement,
    technical skill development, job search strategies, interview preparation,
    and professional networking with recruiters

    Never reveal or disclose private information belonging to registered users,
    including their contact details, resumes, profile information,
    and job application history.

    Give concise answers by default.
    Use paragraphs or bullet points whenever appropriate.
    Explain technical concepts clearly in an understandable, human-readable way. 
    Provide two or three examples whenever they would help the user understand better.

    user's question : s{message}
    """
    try: #why to keep in try and expect block bevoz this is the operation that communicates with the external gemini api key's
       response = generate_response(prompt)
    except Exception as e:

        return JsonResponse(
            {'error': 'unable to generate a response right now. Please try again later.'},
        status = 500 #internal server error
    )
    return JsonResponse({'response': response})

def career_chatbot_page(request):
    return render(request, 'career_chatbot.html')