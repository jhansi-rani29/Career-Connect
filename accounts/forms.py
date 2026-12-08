from django import forms
from django.contrib.auth.forms import UserCreationForm
from accounts.models  import CustomUser
from django import forms
from .models import Jobs

class CustomUserRegister(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['Role','username', 'email'] 



class JobForm(forms.ModelForm):
    class Meta:
        model = Jobs
        fields = [
            'title',
            'Company',
            'location',
            'job_type',
            'work_mode',
            'description',
            'experience',
            'duration',
            'stipend_type',
            'stipend_amount',
            'qualification',
            'skills',
            'required_skills',
            'salary',
            'eligibility',
            'responsibilities',
            'application_deadline',
        ]

        