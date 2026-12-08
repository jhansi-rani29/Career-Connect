from django import forms
from .models import Jobs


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

        