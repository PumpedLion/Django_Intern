from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Mark
from academics.models import StudentProfile, TeachingAssignment
from exams.models import ExamSubject


@login_required
def enter_marks(request):

    if request.user.role != 'TEACHER':
        return render(request, 'errors/forbidden.html')

    assignments = TeachingAssignment.objects.filter(teacher=request.user)

    if request.method == "POST":
        student_id = request.POST.get('student')
        exam_subject_id = request.POST.get('exam_subject')
        marks = request.POST.get('marks')

        # Duplicate check
        existing = Mark.objects.filter(
            student_id=student_id,
            exam_subject_id=exam_subject_id
        ).first()

        if existing:
            messages.warning(request, 'Marks for this student and subject already exist. Update not allowed from here.')
        else:
            Mark.objects.create(
                student_id=student_id,
                exam_subject_id=exam_subject_id,
                marks_obtained=marks
            )
            messages.success(request, 'Marks saved successfully!')

        return redirect('enter_marks')

    students = StudentProfile.objects.all()
    exam_subjects = ExamSubject.objects.all()

    return render(request, 'results/enter_marks.html', {
        'students': students,
        'exam_subjects': exam_subjects,
        'assignments': assignments
    })


@login_required
def student_results(request):

    if request.user.role != 'STUDENT':
        return render(request, 'errors/forbidden.html')

    # Get student profile
    try:
        student_profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        student_profile = None

    # Get all marks for this student
    marks = Mark.objects.filter(student=request.user).select_related(
        'exam_subject__subject',
        'exam_subject__exam_class__exam'
    )

    total_obtained = 0
    total_full = 0
    result_data = []

    for m in marks:
        exam_name = m.exam_subject.exam_class.exam.name
        subject_name = m.exam_subject.subject.name
        full = m.exam_subject.full_marks
        pass_marks = m.exam_subject.pass_marks
        obtained = m.marks_obtained

        percentage = (obtained / full) * 100 if full else 0
        subject_status = 'PASS' if obtained >= pass_marks else 'FAIL'

        result_data.append({
            'exam': exam_name,
            'subject': subject_name,
            'obtained': obtained,
            'full': full,
            'pass_marks': pass_marks,
            'percentage': round(percentage, 2),
            'status': subject_status,
        })

        total_obtained += obtained
        total_full += full

    overall_percentage = (total_obtained / total_full) * 100 if total_full else 0
    status = "PASS" if overall_percentage >= 40 else "FAIL"

    return render(request, 'results/student_results.html', {
        'results': result_data,
        'overall_percentage': round(overall_percentage, 2),
        'status': status,
        'student_profile': student_profile,
        'total_obtained': total_obtained,
        'total_full': total_full,
    })