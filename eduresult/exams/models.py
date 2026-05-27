from django.db import models
from schools.models import School
from academics.models import ClassSection, Subject

# ✅ Exam (First Term, Final, etc.)
class Exam(models.Model):
    school = models.ForeignKey(School, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ✅ Link Exam to Class
class ExamClass(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    class_section = models.ForeignKey(ClassSection, on_delete=models.CASCADE)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.exam.name} - {self.class_section}"


# ✅ Subjects inside Exam
class ExamSubject(models.Model):
    exam_class = models.ForeignKey(ExamClass, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    full_marks = models.IntegerField(default=100)
    pass_marks = models.IntegerField(default=40)

    def __str__(self):
        return f"{self.subject.name} ({self.exam_class})"