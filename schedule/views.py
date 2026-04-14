from .forms import TeacherForm, TeacherInfoForm, CourseForm
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Teacher, TeacherInfo, Course, Student
from .forms import TeacherForm, TeacherInfoForm, CourseForm


# ==================== TEACHER ====================

def teacher_index(request):
    """Список всех преподавателей"""
    teachers = Teacher.objects.prefetch_related('courses', 'info').all()
    return render(request, 'schedule/teacher/index.html', {'teachers': teachers})


def teacher_create(request):
    """Создание преподавателя через форму на сайте"""
    if request.method == 'POST':
        teacher_form = TeacherForm(request.POST)
        info_form = TeacherInfoForm(request.POST)

        if teacher_form.is_valid() and info_form.is_valid():
            teacher = teacher_form.save()
            teacher_info = info_form.save(commit=False)
            teacher_info.teacher = teacher
            teacher_info.save()
            messages.success(request, f'Преподаватель {teacher.last_name} {teacher.first_name} успешно добавлен!')
            return redirect('schedule:teacher_index')
        else:
            messages.error(request, 'Исправьте ошибки в форме')
    else:
        teacher_form = TeacherForm()
        info_form = TeacherInfoForm()

    return render(request, 'schedule/teacher/create.html', {
        'teacher_form': teacher_form,
        'info_form': info_form
    })


# ==================== COURSE ====================

def course_index(request):
    """Список всех курсов"""
    courses = Course.objects.select_related('teacher').prefetch_related('students').all()
    return render(request, 'schedule/course/index.html', {'courses': courses})


def course_create(request):
    """Создание курса через форму на сайте"""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Курс "{course.name}" успешно создан!')
            return redirect('schedule:course_index')
        else:
            messages.error(request, 'Исправьте ошибки в форме')
    else:
        form = CourseForm()

    return render(request, 'schedule/course/create.html', {'form': form})


# ==================== STUDENT ====================

def student_index(request):
    """Список всех студентов"""
    students = Student.objects.prefetch_related('courses').all()
    return render(request, 'schedule/student/index.html', {'students': students})


def course_create(request):
    """Создание курса через форму на сайте"""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Курс "{course.name}" успешно создан!')
            return redirect('schedule:course_index')
        else:
            messages.error(request, 'Исправьте ошибки в форме')
    else:
        form = CourseForm()

    return render(request, 'schedule/course/create.html', {'form': form})