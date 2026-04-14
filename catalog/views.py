from django.shortcuts import render

# Данные для каталога (без БД, в константах)
COURSES = [
    {'id': 1, 'name': 'Python для начинающих', 'author': 'Иван Иванов', 'duration': '4 недели', 'description': 'Изучение основ Python'},
    {'id': 2, 'name': 'Django фреймворк', 'author': 'Петр Петров', 'duration': '6 недель', 'description': 'Создание веб-приложений'},
    {'id': 3, 'name': 'Базы данных SQL', 'author': 'Сидор Сидоров', 'duration': '3 недели', 'description': 'SQL и работа с БД'},
    {'id': 4, 'name': 'JavaScript для фронтенда', 'author': 'Анна Смирнова', 'duration': '5 недель', 'description': 'Основы JavaScript'},
]

AUTHORS = [
    {'id': 1, 'name': 'Иван Иванов', 'bio': 'Эксперт по Python с 10-летним опытом', 'courses': ['Python для начинающих']},
    {'id': 2, 'name': 'Петр Петров', 'bio': 'Разработчик на Django и React', 'courses': ['Django фреймворк']},
    {'id': 3, 'name': 'Сидор Сидоров', 'bio': 'Администратор БД и DBA', 'courses': ['Базы данных SQL']},
    {'id': 4, 'name': 'Анна Смирнова', 'bio': 'Фронтенд-разработчик', 'courses': ['JavaScript для фронтенда']},
]

def index(request):
    """Главная страница"""
    return render(request, 'catalog/index.html')

def courses_list(request):
    """Список курсов"""
    return render(request, 'catalog/courses.html', {'courses': COURSES})

def course_detail(request, course_id):
    """Детальная страница курса"""
    course = next((c for c in COURSES if c['id'] == course_id), None)
    if not course:
        return render(request, 'catalog/not_found.html', {'message': 'Курс не найден'}, status=404)
    return render(request, 'catalog/course_detail.html', {'course': course})

def authors_list(request):
    """Список авторов"""
    return render(request, 'catalog/authors.html', {'authors': AUTHORS})

def author_detail(request, author_id):
    """Детальная страница автора"""
    author = next((a for a in AUTHORS if a['id'] == author_id), None)
    if not author:
        return render(request, 'catalog/not_found.html', {'message': 'Автор не найден'}, status=404)
    return render(request, 'catalog/author_detail.html', {'author': author})

def info(request):
    """Информационная страница"""
    return render(request, 'catalog/info.html')
