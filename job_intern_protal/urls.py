"""job_intern_protal URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static 

from django.urls import path, include
from accounts import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.entry_page, name='entry_page'),
    path('register/', views.register, name='register'),
    path('loginpage/', views.loginpage, name ='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home, name='home'), 
    path('profile/', views.profile, name='profile'),
    path('jobs/', views.jobs,name='jobs' ),
    path('jobs/<int:job_id>/', views.job_details, name='job_details'),
    path('apply/<int:job_id>/', views.apply, name='apply'),
    path('My_Application/', views.My_Application, name='My_Application'),
    path('update_application_status/<int:appl_id>/',views.update_application_status, name ='update_application_status'),
    path('recruiter_application/',views.recruiter_application, name='recruiter_application'),
    path('job_applications/', views.job_applications,name='job_applications'),
    path('post_job/', views.post_job, name='post_job'),
    path('recruiter_dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('delete_post/<int:id>/', views.delete_post, name='delete_post'),
    path('edit_job/<int:id>/', views.edit_job, name='edit_job'),
    path('view_resume/<int:appl_id>/', views.view_resume, name='view_resume'),
    path('saved_jobs/',views.saved_jobs,name='saved_jobs'),
    path('saved_jobs/<int:job_id>/', views.save_job, name='save_job'),
    path('remove_bookmark/<int:saved_job_id>/', views.remove_bookmark, name='remove_bookmark'),
    path('projects/', views.projects, name='projects'),
    path('projects/add/', views.add_project, name='add_project'),
    path('projects/edit/<int:project_id>/', views.edit_project, name='edit_project'),
    path('projects/delete/<int:project_id>/', views.delete_project, name='delete_project'),
    path('my_activity/', views.my_activity, name='my_activity'),
    path('internships/', views.internships, name='internships'),
    path('ai_recommendations/', views.ai_recommendations, name='ai_recommendations'),
    path('career_chatbot/', views.career_chatbot, name='career_chatbot'),
    path('career-chatbot/', views.career_chatbot_page, name='career-chatbot'),
]
if settings.DEBUG:
   urlpatterns += static(
       settings.MEDIA_URL,
       document_root = settings.MEDIA_ROOT
   )
 


