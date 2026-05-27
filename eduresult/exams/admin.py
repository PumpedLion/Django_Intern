from django.contrib import admin
from .models import Exam, ExamClass, ExamSubject

admin.site.register(Exam)
admin.site.register(ExamClass)
admin.site.register(ExamSubject)