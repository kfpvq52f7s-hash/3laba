from django.contrib import admin
from .models import Teacher, TeacherInfo, Student, Course


class TeacherInfoInline(admin.StackedInline):
    model = TeacherInfo
    can_delete = False


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'email', 'phone']
    search_fields = ['last_name', 'first_name', 'email']
    inlines = [TeacherInfoInline]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'email', 'birth_date']
    search_fields = ['last_name', 'first_name', 'email']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'teacher', 'students_count']
    list_filter = ['teacher']
    search_fields = ['name']
    filter_horizontal = ['students']

    def students_count(self, obj):
        return obj.students.count()
    students_count.short_description = 'Студентов'