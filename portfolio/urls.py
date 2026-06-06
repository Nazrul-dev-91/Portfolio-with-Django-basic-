from django.urls import path
from .views import *

urlpatterns = [
    # --- Public Showcase Routes ---
    path('', PortfolioHomePage, name='portfolio_home'),
    path('contact/', ContactPage, name='contact'),
    path('resume/', ResumeViewPage, name='resume_view'),
    
    # --- Administrative Cockpit Terminal Route ---
    path('dashboard/', AdminDashboardPage, name='dashboard'),
    
    # --- Skill Metric CRUD Control Streams ---
    path('skill/add/', AddSkillView, name='add_skill'),
    path('skill/edit/<int:pk>/', EditSkillView, name='edit_skill'),
    path('skill/delete/<int:pk>/', DeleteSkillView, name='delete_skill'),
    
    # --- Project Workspace CRUD Control Streams ---
    path('project/add/', AddProjectView, name='add_project'),
    path('project/edit/<int:pk>/', EditProjectView, name='edit_project'),
    path('project/delete/<int:pk>/', DeleteProjectView, name='delete_project'),
    
    # --- Corporate Timeline CRUD Control Streams ---
    path('experience/add/', AddExperienceView, name='add_experience'),
    path('experience/edit/<int:pk>/', EditExperienceView, name='edit_experience'),
    path('experience/delete/<int:pk>/', DeleteExperienceView, name='delete_experience'),
    
    # --- Academic Education CRUD Control Streams ---
    path('education/add/', AddEducationView, name='add_education'),
    path('education/edit/<int:pk>/', EditEducationView, name='edit_education'),
    path('education/delete/<int:pk>/', DeleteEducationView, name='delete_education'),
    
    # --- Authentication Gateways System ---
    path('login/', LoginPage, name='login'),
    path('register/', RegisterPage, name='register'),
    path('logout/', LogoutPage, name='logout'),
]
