from django.contrib import admin
from .models import JobSeekerProfile
from .models import Jobs
from .models import Application
admin.site.register(JobSeekerProfile)
admin.site.register(Jobs)
admin.site.register( Application)
# Register your models here.
