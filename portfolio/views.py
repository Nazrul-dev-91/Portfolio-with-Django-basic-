from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import *
from .forms import *

def PortfolioHomePage(req):
    profile, skills, projects, experiences, education = None, [], [], [], []
    try:
        profile = AdminProfileModel.objects.first()
        skills = SkillModel.objects.all()
        projects = ProjectModel.objects.all()
        experiences = ExperienceModel.objects.all().order_by('-start_date')
        education = EducationModel.objects.all()
    except Exception:
        pass
        
    context = {
        'profile': profile, 'skills': skills, 'projects': projects,
        'experiences': experiences, 'education': education
    }
    return render(req, 'base.html', context)

def ContactPage(req):
    if req.method == 'POST':
        form = PortfolioContactForm(req.POST)
        try:
            if form.is_valid():
                contact_instance = form.save()
                try:
                    mail_subject = f"Portfolio Alert: {contact_instance.subject}"
                    mail_body = (
                        f"You received a new visitor message from your web portfolio:\n\n"
                        f"👤 Sender: {contact_instance.name}\n"
                        f"📧 Email: {contact_instance.email}\n\n"
                        f"💬 Content:\n{contact_instance.message}"
                    )
                    send_mail(
                        mail_subject,
                        mail_body,
                        settings.EMAIL_HOST_USER,
                        [settings.ADMIN_PERSONAL_EMAIL],
                        fail_silently=False,
                    )
                except Exception:
                    pass  
                messages.success(req, 'Thank you! Your message has been sent successfully.')
                return redirect('portfolio_home')
        except Exception:
            messages.error(req, 'Critical Error occurred while storing entry.')
    else:
        form = PortfolioContactForm()
    return render(req, 'contact.html', {'form': form, 'title': 'Get In Touch'})

def ResumeViewPage(req):
    profile, skills, experiences, education = None, [], [], []
    try:
        profile = AdminProfileModel.objects.first()
        skills = SkillModel.objects.all()
        experiences = ExperienceModel.objects.all().order_by('-start_date')
        education = EducationModel.objects.all()
    except Exception:
        pass
    context = {
        'profile': profile, 'skills': skills,
        'experiences': experiences, 'education': education
    }
    return render(req, 'resume.html', context)

@login_required
def AdminDashboardPage(req):
    try:
        profile, created = AdminProfileModel.objects.get_or_create(user=req.user)
        messages_received = ContactMessageModel.objects.all().order_by('-created_at')
        skills = SkillModel.objects.all()
        projects = ProjectModel.objects.all()
        experiences = ExperienceModel.objects.all()
        education = EducationModel.objects.all()
        
        if req.method == 'POST':
            form = AdminProfileForm(req.POST, req.FILES, instance=profile)
            if form.is_valid():
                form.save()
                messages.success(req, 'Administrative profile refreshed successfully!')
                return redirect('dashboard')
        else:
            form = AdminProfileForm(instance=profile)
            
        context = {
            'form': form, 'messages_received': messages_received,
            'skills': skills, 'projects': projects, 'experiences': experiences,
            'education': education, 'title': 'Admin Master Terminal'
        }
        return render(req, 'dashboard.html', context)
    except Exception:
        return redirect('portfolio_home')

# --- SKILL MANAGEMENT VIEW & DELETE LOGIC ---
@login_required
def AddSkillView(req):
    try:
        if req.method == 'POST':
            form = SkillForm(req.POST)
            if form.is_valid():
                form.save()
                messages.success(req, 'New skill added successfully!')
                return redirect('add_skill')
        else:
            form = SkillForm()
        skills = SkillModel.objects.all()
        return render(req, 'manage_form.html', {'form': form, 'skills': skills, 'title': 'Add New Skill'})
    except Exception:
        return redirect('dashboard')

@login_required
def EditSkillView(req, pk):
    try:
        instance = SkillModel.objects.get(pk=pk)
        if req.method == 'POST':
            form = SkillForm(req.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(req, 'Skill dataset altered successfully!')
                return redirect('add_skill')
        else:
            form = SkillForm(instance=instance)
        skills = SkillModel.objects.all()
        return render(req, 'manage_form.html', {'form': form, 'skills': skills, 'title': 'Modify Skill Metrics'})
    except Exception:
        return redirect('dashboard')

@login_required
def DeleteSkillView(req, pk):
    try:
        instance = SkillModel.objects.get(pk=pk)
        instance.delete()
        messages.success(req, 'Skill trace dropped from system memory registry.')
    except Exception:
        messages.error(req, 'Target execution node broken.')
    return redirect('add_skill')

# --- PROJECT MANAGEMENT VIEW & DELETE LOGIC ---
@login_required
def AddProjectView(req):
    try:
        if req.method == 'POST':
            form = ProjectForm(req.POST, req.FILES)
            if form.is_valid():
                form.save()
                messages.success(req, 'New workspace project added successfully!')
                return redirect('add_project')
        else:
            form = ProjectForm()
        projects = ProjectModel.objects.all()
        return render(req, 'manage_form.html', {'form': form, 'projects': projects, 'title': 'Add New Project'})
    except Exception:
        return redirect('dashboard')

@login_required
def EditProjectView(req, pk):
    try:
        instance = ProjectModel.objects.get(pk=pk)
        if req.method == 'POST':
            form = ProjectForm(req.POST, req.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(req, 'Project configurations updated!')
                return redirect('add_project')
        else:
            form = ProjectForm(instance=instance)
        projects = ProjectModel.objects.all()
        return render(req, 'manage_form.html', {'form': form, 'projects': projects, 'title': 'Edit Project Workspace'})
    except Exception:
        return redirect('dashboard')

@login_required
def DeleteProjectView(req, pk):
    try:
        instance = ProjectModel.objects.get(pk=pk)
        instance.delete()
        messages.success(req, 'Project deployment block clean-flushed.')
    except Exception:
        messages.error(req, 'Target workspace registry trace error.')
    return redirect('add_project')

# --- EXPERIENCE MANAGEMENT VIEW & DELETE LOGIC ---
@login_required
def AddExperienceView(req):
    try:
        if req.method == 'POST':
            form = ExperienceForm(req.POST)
            if form.is_valid():
                form.save()
                messages.success(req, 'Professional timeline data recorded!')
                return redirect('add_experience')
        else:
            form = ExperienceForm()
        experiences = ExperienceModel.objects.all().order_by('-start_date')
        return render(req, 'manage_form.html', {'form': form, 'experiences': experiences, 'title': 'Add Professional Timeline'})
    except Exception:
        return redirect('dashboard')

@login_required
def EditExperienceView(req, pk):
    try:
        instance = ExperienceModel.objects.get(pk=pk)
        if req.method == 'POST':
            form = ExperienceForm(req.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(req, 'Corporate timeline synchronization complete!')
                return redirect('add_experience')
        else:
            form = ExperienceForm(instance=instance)
        experiences = ExperienceModel.objects.all().order_by('-start_date')
        return render(req, 'manage_form.html', {'form': form, 'experiences': experiences, 'title': 'Update Corporate History'})
    except Exception:
        return redirect('dashboard')

@login_required
def DeleteExperienceView(req, pk):
    try:
        instance = ExperienceModel.objects.get(pk=pk)
        instance.delete()
        messages.success(req, 'Corporate trace index removed.')
    except Exception:
        messages.error(req, 'Node isolation mapping failure.')
    return redirect('add_experience')

# --- EDUCATION MANAGEMENT VIEW & DELETE LOGIC ---
@login_required
def AddEducationView(req):
    try:
        if req.method == 'POST':
            form = EducationForm(req.POST)
            if form.is_valid():
                form.save()
                messages.success(req, 'Academic education entry pushed successfully!')
                return redirect('add_education')
        else:
            form = EducationForm()
        education = EducationModel.objects.all()
        return render(req, 'manage_form.html', {'form': form, 'education': education, 'title': 'Add Academic Record'})
    except Exception:
        return redirect('dashboard')

@login_required
def EditEducationView(req, pk):
    try:
        instance = EducationModel.objects.get(pk=pk)
        if req.method == 'POST':
            form = EducationForm(req.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(req, 'Academic records rewritten successfully!')
                return redirect('add_education')
            else:form = EducationForm(instance=instance)
            education = EducationModel.objects.all()
            return render(req, 'manage_form.html', {'form': form, 'education': education, 'title': 'Edit Institutional Record'})
    except Exception:return redirect('dashboard')

@login_required
def DeleteEducationView(req, pk):
    try:
        instance = EducationModel.objects.get(pk=pk)
        instance.delete()
        messages.success(req, 'Academic parameter dataset removed successfully.')
    except Exception:messages.error(req, 'Validation trace missing.')
    return redirect('add_education')

#--- AUTHENTICATION SYSTEMS ---
def RegisterPage(req):
    try:
        if req.method == 'POST':
            form = PortfolioRegisterForm(req.POST)
            if form.is_valid():
                form.save()
                messages.success(req, 'System owner account provisioned successfully.')
                return redirect('login')
            else:form = PortfolioRegisterForm()
            return render(req, 'authform.html', {'form': form, 'title': 'System Admin Registration'})
    except Exception:
        return redirect('portfolio_home')
    
def LoginPage(req):
    try:
        if req.method == 'POST':
            form = PortfolioLoginForm(data=req.POST)
            if form.is_valid():
                user = form.get_user()
                login(req, user)
                messages.success(req, f'Security validation cleared. Welcome, {user.username}.')
                return redirect('dashboard')
            else:messages.error(req, 'Invalid credentials.')
        else:form = PortfolioLoginForm()
        return render(req, 'login.html', {'form': form, 'title': 'Terminal Secure Handshake'})
    except Exception:return redirect('portfolio_home')
    
def LogoutPage(req):
    try:
        logout(req)
        messages.success(req, 'Session securely flushed.')
    except Exception:
        pass
    return redirect('portfolio_home')
