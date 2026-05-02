from django.urls import path
from .views import teacher_dashboard, student_dashboard, school_admin_dashboard

urlpatterns = [
    path('teacher/', teacher_dashboard, name='teacher_dashboard'),
    path('student/', student_dashboard, name='student_dashboard'),
    path('school-admin/', school_admin_dashboard, name='school_admin_dashboard'),
]