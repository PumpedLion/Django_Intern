from django.contrib import admin
from .models import ClassSection, Subject, StudentProfile, TeachingAssignment

admin.site.register(ClassSection)
admin.site.register(Subject)
admin.site.register(StudentProfile)
admin.site.register(TeachingAssignment)