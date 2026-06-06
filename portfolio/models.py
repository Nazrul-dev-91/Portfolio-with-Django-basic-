from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    groups = models.ManyToManyField('auth.Group',related_name='custom_portfolio_user_set',blank=True)
    user_permissions = models.ManyToManyField('auth.Permission',related_name='custom_portfolio_user_permissions_set',blank=True)

class AdminProfileModel(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, null=True, blank=True)
    designation = models.CharField(max_length=100, null=True, blank=True)
    about_me = models.TextField(null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.CharField(max_length=150, null=True, blank=True)
    profile_pic = models.ImageField(upload_to='portfolio/profile/', null=True, blank=True)

    def __str__(self):
        return self.name or self.user.username

class SkillModel(models.Model):
    name = models.CharField(max_length=50, unique=True)
    proficiency = models.IntegerField(default=100) 

    def __str__(self):
        return self.name

class ProjectModel(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    technologies = models.ManyToManyField(SkillModel, blank=True)
    project_url = models.URLField(null=True, blank=True)
    image = models.ImageField(upload_to='portfolio/projects/', null=True, blank=True)

    def __str__(self):
        return self.title

class ExperienceModel(models.Model):
    company_name = models.CharField(max_length=100, null=True, blank=True)
    role = models.CharField(max_length=100, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True, help_text="Keep blank if currently working here")
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.role} at {self.company_name}"

class EducationModel(models.Model):
    degree = models.CharField(max_length=100, null=True, blank=True)
    institution = models.CharField(max_length=100, null=True, blank=True)
    passing_year = models.CharField(max_length=4, null=True, blank=True)
    result = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.degree

class ContactMessageModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"
