from django.urls import path
from . import views

app_name = 'schedule'

urlpatterns = [
    path('teachers/', views.teacher_index, name='teacher_index'),
    path('teachers/create/', views.teacher_create, name='teacher_create'),
    path('courses/', views.course_index, name='course_index'),
    path('courses/create/', views.course_create, name='course_create'),
    path('students/', views.student_index, name='student_index'),
    path('courses/create/', views.course_create, name='course_create'),
]