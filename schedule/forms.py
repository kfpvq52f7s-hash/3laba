from django import forms
from .models import Teacher, TeacherInfo, Course

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email', 'phone']
        help_texts = {
            'first_name': 'Введите имя преподавателя',
            'last_name': 'Введите фамилию преподавателя',
            'email': 'Укажите действующий email (будет использоваться для связи)',
            'phone': 'Формат: +7 (XXX) XXX-XX-XX',
        }

class TeacherInfoForm(forms.ModelForm):
    class Meta:
        model = TeacherInfo
        fields = ['bio', 'experience_years', 'office']
        help_texts = {
            'bio': 'Краткая биография преподавателя',
            'experience_years': 'Количество лет опыта работы',
            'office': 'Номер кабинета для консультаций',
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'description', 'teacher', 'price']
        help_texts = {
            'name': 'Введите полное название курса',
            'description': 'Краткое описание содержания курса',
            'teacher': 'Выберите преподавателя из списка',
            'price': 'Стоимость курса в рублях',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }