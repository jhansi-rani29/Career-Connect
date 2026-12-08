from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
class CustomUser(AbstractUser):
    Roles_choice = (
        ('Job_seeker' , 'Job_Seeker'), #left side to store in db , right- to display
        ('Recruiter' , 'Recruiter')
    )
    Role = models.CharField(max_length=20,
    choices = Roles_choice
    )
class JobSeekerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE) #one to one realtionship
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10)
    profile_picture = models.ImageField(upload_to = 'profile_picture/', blank=True,null=True)
    location = models.CharField(max_length=150, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    portfolio_url = models.URLField(blank=True)
    education = models.TextField(blank=True)
    about = models.TextField(blank=True, default='')
    # Skills
    skills = models.TextField(blank=True)

    # Experience
    experience_type = models.CharField(
        max_length=20,
        choices=[
            ('fresher', 'Fresher'),
            ('experienced', 'Experienced'),
        ],
        default='fresher'
    )

    experience_details = models.TextField(blank=True)

    # Certifications
    certifications = models.TextField(blank=True)

    # Achievements
    achievements = models.TextField(blank=True)

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.full_name

class project(models.Model):
    profile = models.ForeignKey(
        JobSeekerProfile,
        on_delete=models.CASCADE,
        related_name='projects'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    technologies_used = models.TextField()
    key_features = models.TextField(blank=True)
    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)
    project_image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )
    start_date = models.DateField(blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)

    def _str_(self):
        return self.title

# Create your models here.
class Jobs(models.Model):
    title = models.CharField(max_length=100)
    Company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    job_type = models.CharField(
        max_length=100 ,
        choices=[
       ( 'Full-time','Full-time'),
       ( 'Internship','Internship'),
    ]
    )
    work_mode = models.CharField(max_length=100)
    description = models.TextField()
    experience = models.CharField(max_length=200, null=True, blank=True)
    qualification = models.CharField(max_length=100, null=True, blank=True)
    skills = models.TextField(null=True, blank=True)
    required_skills = models.TextField(null = True, blank = True)
    experience = models.CharField(max_length=200, null=True, blank=True)
    duration = models.CharField(max_length=100, null = True, blank = True)
    stipend_type = models.CharField(max_length=100,null=True, blank = True)
    stipend_amount = models.DecimalField(max_digits=10,decimal_places=2, null = True,blank=True)
    salary = models.CharField(max_length=100, null=True, blank=True)
    eligibility = models.CharField(max_length=100, null=True, blank=True)
    responsibilities = models.TextField(null=True, blank=True)
    application_deadline = models.DateField(null=True, blank=True)
    posted_at = models.DateTimeField(auto_now_add=True)
    recruiter = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

class Application(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    job = models.ForeignKey(Jobs, on_delete=models.CASCADE )
    Resume = models.FileField(upload_to='resume/')
    cover_letter = models.TextField()
    STATUS_CHOICES = [
    ('Applied', 'Applied'),
    ('Under Review', 'Under Review'),
    ('Shortlisted', 'Shortlisted'),
    ('Rejected', 'Rejected'),
    ('Selected', 'Selected'),
    
]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Applied')
    applied_at = models.DateTimeField(auto_now_add=True)

class SavedJob(models.Model):
    jobseeker = models.ForeignKey(JobSeekerProfile,on_delete=models.CASCADE)
    job = models.ForeignKey(Jobs, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['jobseeker','job'],
                name='unique_saved_job')
        ]

