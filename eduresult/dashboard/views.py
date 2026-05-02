from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from academics.models import TeachingAssignment, StudentProfile, ClassSection, Subject
from results.models import Mark
from schools.models import School
from exams.models import Exam
from accounts.models import User


@login_required
def teacher_dashboard(request):
    if request.user.role != "TEACHER":
        return redirect('/')
    assignments = TeachingAssignment.objects.filter(teacher=request.user).select_related(
        'subject', 'class_section'
    )
    return render(request, 'dashboard/teacher.html', {
        'assignments': assignments,
    })


@login_required
def student_dashboard(request):
    if request.user.role != "STUDENT":
        return redirect('/')
    marks = Mark.objects.filter(student=request.user).select_related('exam_subject')
    total_obtained = sum(m.marks_obtained for m in marks)
    total_full = sum(m.exam_subject.full_marks for m in marks)
    overall_pct = round((total_obtained / total_full) * 100, 1) if total_full else 0
    status = 'PASS' if overall_pct >= 40 else ('FAIL' if marks.exists() else 'N/A')
    try:
        profile = StudentProfile.objects.select_related('class_section').get(user=request.user)
    except StudentProfile.DoesNotExist:
        profile = None
    return render(request, 'dashboard/student.html', {
        'marks_count': marks.count(),
        'overall_pct': overall_pct,
        'status': status,
        'profile': profile,
    })


@login_required
def school_admin_dashboard(request):
    if request.user.role != "SCHOOL_ADMIN":
        return redirect('/')
    school = request.user.school
    context = {
        'teacher_count': User.objects.filter(school=school, role='TEACHER').count(),
        'student_count': User.objects.filter(school=school, role='STUDENT').count(),
        'class_count':   ClassSection.objects.filter(school=school).count(),
        'exam_count':    Exam.objects.filter(school=school).count(),
    }
    return render(request, 'dashboard/school_admin.html', context)