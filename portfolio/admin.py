from django.contrib import admin
from .models import *

admin.site.register([CustomUser,AdminProfileModel,SkillModel,ProjectModel,ExperienceModel,EducationModel,ContactMessageModel])
