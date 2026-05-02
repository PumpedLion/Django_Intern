from django.urls import path
from .views import enter_marks, student_results

urlpatterns = [
    path('enter-marks/', enter_marks, name='enter_marks'),
    path('my-results/', student_results, name='student_results'),

]