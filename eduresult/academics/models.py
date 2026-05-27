from django.db import models
from accounts.models import User
from schools.models import School

# ✅ Class + Section
class ClassSection(models.Model):
    school = models.ForeignKey(School, on_delete=models.CASCADE)
    grade = models.CharField(max_length=50)   # e.g. Grade 11
    section = models.CharField(max_length=10) # e.g. A

    def __str__(self):
        return f"{self.grade} - {self.section}"


# ✅ Subject
class Subject(models.Model):
    school = models.ForeignKey(School, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ✅ Student Profile (extra info)
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    class_section = models.ForeignKey(ClassSection, on_delete=models.CASCADE)
    symbol_number = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.user.username


# ✅ Teacher Assignment
class TeachingAssignment(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'TEACHER'})
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    class_section = models.ForeignKey(ClassSection, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.teacher.username} - {self.subject.name}"