from django.db import models

class Teacher(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Телефон")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"


class TeacherInfo(models.Model):
    teacher = models.OneToOneField(
        Teacher,
        on_delete=models.CASCADE,
        related_name='info',
        verbose_name="Преподаватель"
    )
    bio = models.TextField(blank=True, verbose_name="Биография")
    experience_years = models.PositiveIntegerField(default=0, verbose_name="Опыт (лет)")
    office = models.CharField(max_length=50, blank=True, verbose_name="Кабинет")

    def __str__(self):
        return f"Информация о {self.teacher}"

    class Meta:
        verbose_name = "Информация о преподавателе"
        verbose_name_plural = "Информация о преподавателях"


class Student(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    email = models.EmailField(unique=True, verbose_name="Email")
    birth_date = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    enrolled_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата зачисления")

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    class Meta:
        verbose_name = "Студент"
        verbose_name_plural = "Студенты"


class Course(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название курса")
    description = models.TextField(blank=True, verbose_name="Описание")
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses',
        verbose_name="Преподаватель"
    )
    students = models.ManyToManyField(
        Student,
        blank=True,
        related_name='courses',
        verbose_name="Студенты"
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Стоимость")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"