from django import forms
from .models import JobSeekerProfile, project

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields =['full_name',
    'phone_number',
    'profile_picture',
    'location',
    'about',
    'github_url',
    'linkedin_url',
    'portfolio_url',
    'education',
    'skills',
    'experience_type',
    'experience_details',
    'certifications',
    'achievements',
    'resume',
]
class ProjectForm(forms.ModelForm):
    class Meta:
        model = project
        fields = [
            'title',
            'description',
            'technologies_used',
            'key_features',
            'github_url',
            'live_demo_url',
            'project_image',
            'start_date',
            'completion_date',
        ]