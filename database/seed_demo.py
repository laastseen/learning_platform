"""Заполнение БД демо-данными. Запуск: python -m database.seed_demo"""

import hashlib
import sqlite3
from pathlib import Path
from typing import Optional

SCHEMA_PATH = Path(__file__).resolve().parent / 'schema.sql'
DEFAULT_DB_PATH = Path(__file__).resolve().parent / 'learning_platform.db'


def password_hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


ADMIN_HASH = password_hash('admin123')
STUDENT_HASH = password_hash('student123')


CATEGORIES = [
    (1, 'Python', 'Основы и продвинутые темы Python'),
    (2, 'Веб-разработка', 'HTML, CSS, HTTP и Flask'),
    (3, 'Базы данных', 'SQL, проектирование и оптимизация'),
    (4, 'Git и DevOps', 'Контроль версий и деплой'),
    (5, 'Алгоритмы', 'Структуры данных и сложность'),
    (6, 'JavaScript', 'Основы фронтенда'),
]

ARTICLES = [
    ('Введение в Python', 'Python — интерпретируемый язык с читаемым синтаксисом. Его используют в вебе, data science, автоматизации и ML. Главные преимущества: простота, большая экосистема библиотек и активное сообщество.', 1, 1, 5),
    ('Переменные и типы данных', 'В Python переменные создаются при присваивании. Основные типы: int, float, str, bool, list, dict, set, tuple. Динамическая типизация означает, что тип определяется в runtime.', 1, 1, 6),
    ('Списки и словари', 'list хранит упорядоченную коллекцию, dict — пары ключ-значение. Методы append, extend, get, keys, values — базовый инструментарий разработчика.', 1, 2, 8),
    ('Функции и модули', 'def объявляет функцию. Модули группируют код: import math, from os import path. Docstring документирует поведение функции.', 1, 2, 7),
    ('ООП в Python', 'Классы описывают объекты: __init__, наследование, инкапсуляция, полиморфизм. dataclass упрощает создание моделей данных.', 1, 3, 10),
    ('Основы HTML', 'HTML задаёт структуру страницы: заголовки, параграфы, ссылки, формы. Семантические теги header, nav, main, footer улучшают доступность.', 2, 1, 5),
    ('CSS: селекторы и flexbox', 'CSS оформляет вёрстку. Flexbox выравнивает элементы по осям. Box model: content, padding, border, margin.', 2, 1, 6),
    ('HTTP и REST', 'HTTP — протокол клиент-серверного обмена. Методы GET, POST, PUT, DELETE. REST API строится на ресурсах и статус-кодах.', 2, 2, 9),
    ('Flask: маршруты и шаблоны', 'Flask регистрирует маршруты через @app.route. Jinja2 рендерит HTML. Blueprints делят приложение на модули.', 2, 2, 8),
    ('Что такое SQL', 'SQL — язык запросов к реляционным БД. SELECT, INSERT, UPDATE, DELETE. JOIN связывает таблицы по ключам.', 3, 1, 6),
    ('Нормализация БД', 'Нормализация убирает дублирование данных. 1NF, 2NF, 3NF — классические формы. Баланс между нормализацией и производительностью важен на практике.', 3, 2, 9),
    ('Индексы и производительность', 'Индекс ускоряет SELECT, но замедляет INSERT/UPDATE. EXPLAIN показывает план запроса. Составные индексы полезны для фильтров по нескольким полям.', 3, 3, 10),
    ('Git: commit и branch', 'git init создаёт репозиторий. commit фиксирует снимок. branch — параллельная линия разработки. merge объединяет изменения.', 4, 1, 5),
    ('Pull Request workflow', 'Feature branch → PR → code review → merge. CI запускает тесты автоматически. Conventional commits улучшают историю.', 4, 2, 7),
    ('Docker для разработчика', 'Docker упаковывает приложение в контейнер. Dockerfile описывает образ. docker-compose поднимает несколько сервисов.', 4, 3, 9),
    ('Массивы и сложность O(n)', 'Массив даёт O(1) доступ по индексу. Поиск без индекса — O(n). Понимание Big O помогает выбирать структуры данных.', 5, 1, 6),
    ('Стек, очередь, хеш-таблица', 'Стек — LIFO, очередь — FIFO. dict в Python — хеш-таблица со средним O(1) для get/set.', 5, 2, 8),
    ('Рекурсия и сортировки', 'Рекурсия решает задачи «разделяй и властвуй». QuickSort и MergeSort — классические алгоритмы сортировки.', 5, 3, 10),
    ('JavaScript: переменные', 'let и const — блочная область видимости. const не делает объект неизменяемым, только переприсваивание. typeof возвращает тип.', 6, 1, 5),
    ('DOM и события', 'document.querySelector находит элемент. addEventListener обрабатывает клики и ввод. Event delegation снижает число обработчиков.', 6, 2, 7),
]

QUIZ_TESTS = [
    {
        'title': 'Python: основы',
        'description': 'Типы данных, синтаксис, базовые операции',
        'category_id': 1, 'level_id': 1, 'time': 15,
        'questions': [
            ('Какой тип для целых чисел?', ['int', 'str', 'float'], 0),
            ('Как вывести текст?', ['print()', 'echo()', 'console.log()'], 0),
            ('Как создать список?', ['[]', '{}', '()'], 0),
            ('Что делает len()?', ['Возвращает длину', 'Сортирует', 'Удаляет'], 0),
            ('Как объявить функцию?', ['def', 'func', 'function'], 0),
        ],
    },
    {
        'title': 'Python: коллекции',
        'description': 'Списки, словари, множества, кортежи',
        'category_id': 1, 'level_id': 2, 'time': 20,
        'questions': [
            ('Метод добавления в list?', ['append', 'push', 'add'], 0),
            ('dict хранит', ['ключ-значение', 'только числа', 'биты'], 0),
            ('Кортеж изменяем?', ['Нет', 'Да', 'Только в Python 2'], 0),
            ('set убирает', ['дубликаты', 'ключи', 'индексы'], 0),
            ('Срез [1:3] включает индекс 3?', ['Нет', 'Да', 'Зависит'], 0),
        ],
    },
    {
        'title': 'Python: ООП',
        'description': 'Классы, наследование, методы',
        'category_id': 1, 'level_id': 3, 'time': 25,
        'questions': [
            ('Конструктор класса', ['__init__', '__new__', '__call__'], 0),
            ('self — это', ['экземпляр класса', 'модуль', 'декоратор'], 0),
            ('Наследование позволяет', ['переиспользовать код', 'удалить файлы', 'компилировать'], 0),
            ('@property делает', ['геттер/сеттер', 'статический метод', 'абстракцию'], 0),
            ('Магический метод str', ['__str__', '__repr__', '__format__'], 0),
        ],
    },
    {
        'title': 'HTML и CSS',
        'description': 'Разметка и базовые стили',
        'category_id': 2, 'level_id': 1, 'time': 15,
        'questions': [
            ('Тег ссылки', ['<a>', '<link>', '<href>'], 0),
            ('display: flex для', ['flexbox', 'grid only', 'tables'], 0),
            ('#id в CSS — это', ['идентификатор', 'класс', 'тег'], 0),
            ('alt в img нужен для', ['доступности', 'анимации', 'кэша'], 0),
            ('HTTP статус 404', ['Not Found', 'OK', 'Server Error'], 0),
        ],
    },
    {
        'title': 'Flask и веб',
        'description': 'Маршруты, сессии, формы',
        'category_id': 2, 'level_id': 2, 'time': 20,
        'questions': [
            ('Декоратор маршрута', ['@app.route', '@url_for', '@blueprint'], 0),
            ('render_template использует', ['Jinja2', 'React', 'Vue'], 0),
            ('session хранит', ['данные пользователя', 'CSS', 'SQL'], 0),
            ('request.method — это', ['HTTP метод', 'имя функции', 'шаблон'], 0),
            ('Blueprint для', ['модульности', 'компиляции', 'миграций'], 0),
        ],
    },
    {
        'title': 'SQL основы',
        'description': 'SELECT, JOIN, агрегаты',
        'category_id': 3, 'level_id': 1, 'time': 15,
        'questions': [
            ('Выборка данных', ['SELECT', 'GET', 'FETCH'], 0),
            ('JOIN объединяет', ['таблицы', 'файлы', 'сервера'], 0),
            ('PRIMARY KEY', ['уникальный идентификатор', 'индекс только для чтения', 'внешний ключ'], 0),
            ('COUNT(*) считает', ['строки', 'столбцы', 'байты'], 0),
            ('WHERE фильтрует', ['строки', 'столбцы', 'индексы'], 0),
        ],
    },
    {
        'title': 'Git',
        'description': 'Коммиты, ветки, merge',
        'category_id': 4, 'level_id': 1, 'time': 15,
        'questions': [
            ('Сохранить изменения', ['git commit', 'git save', 'git store'], 0),
            ('git status показывает', ['состояние рабочей директории', 'логи сервера', 'remote URL only'], 0),
            ('git pull = fetch +', ['merge', 'push', 'rebase only'], 0),
            ('Разрешить конфликт нужно', ['вручную в файлах', 'удалить .git', 'перезагрузить ПК'], 0),
            ('git clone', ['копирует репозиторий', 'удаляет ветку', 'создаёт tag'], 0),
        ],
    },
    {
        'title': 'Алгоритмы',
        'description': 'Сложность и структуры данных',
        'category_id': 5, 'level_id': 2, 'time': 20,
        'questions': [
            ('Поиск в неотсортированном массиве', ['O(n)', 'O(1)', 'O(log n)'], 0),
            ('Стек работает по принципу', ['LIFO', 'FIFO', 'Random'], 0),
            ('Бинарный поиск требует', ['отсортированный массив', 'хеш-таблицу', 'граф'], 0),
            ('Хеш-таблица в среднем', ['O(1) lookup', 'O(n) lookup', 'O(log n) lookup'], 0),
            ('QuickSort в среднем', ['O(n log n)', 'O(n^2) always', 'O(1)'], 0),
        ],
    },
    {
        'title': 'JavaScript базовый',
        'description': 'Синтаксис и DOM',
        'category_id': 6, 'level_id': 1, 'time': 15,
        'questions': [
            ('Объявление константы', ['const', 'define', 'final'], 0),
            ('Строгое сравнение', ['===', '==', '='], 0),
            ('querySelector возвращает', ['первый элемент', 'массив всех', 'строку HTML'], 0),
            ('JSON.parse', ['строку в объект', 'объект в строку', 'XML в JSON'], 0),
            ('addEventListener вешает', ['обработчик события', 'CSS класс', 'SQL запрос'], 0),
        ],
    },
    {
        'title': 'Комплексный экзамен',
        'description': 'Смешанные вопросы по платформе',
        'category_id': 2, 'level_id': 3, 'time': 30,
        'questions': [
            ('SQLite файл БД', ['один файл на диске', 'требует сервер Oracle', 'только в облаке'], 0),
            ('Flask secret_key для', ['подписи сессий', 'CSS', 'SQL индексов'], 0),
            ('SHA-256 в проекте для', ['хеша пароля', 'шифрования AES', 'сжатия'], 0),
            ('Jinja2 {% block %} для', ['наследования шаблонов', 'SQL', 'маршрутов'], 0),
            ('gunicorn — это', ['WSGI сервер', 'база данных', 'IDE'], 0),
        ],
    },
]

CODING_TESTS = [
    {
        'title': 'Coding: Hello Python',
        'description': 'Первые шаги в синтаксисе Python',
        'category_id': 1, 'level_id': 1, 'time': 20,
        'steps': [
            ('Выведите Hello, Python!', 'print("Hello, Python!")', 15),
            ('Создайте x = 10', 'x=10', 15),
            ('Создайте список a = [1, 2, 3]', 'a=[1,2,3]', 15),
        ],
    },
    {
        'title': 'Coding: Циклы',
        'description': 'for и range',
        'category_id': 1, 'level_id': 2, 'time': 25,
        'steps': [
            ('Цикл for i in range(3): pass', 'foriinrange(3):\n    pass', 20),
            ('Сумма: s=0; for i in range(4): s+=i', 's=0\nforiinrange(4):\n    s+=i', 20),
            ('List comprehension [x*2 for x in range(3)]', '[x*2forxinrange(3)]', 20),
        ],
    },
    {
        'title': 'Coding: Функции',
        'description': 'def и return',
        'category_id': 1, 'level_id': 2, 'time': 25,
        'steps': [
            ('def add(a, b): return a+b', 'defadd(a,b):\n    returna+b', 20),
            ('Вызов add(2, 3)', 'add(2,3)', 15),
            ('lambda x: x * 2', 'lambdax:x*2', 15),
        ],
    },
    {
        'title': 'Coding: HTML-теги',
        'description': 'Базовая разметка',
        'category_id': 2, 'level_id': 1, 'time': 20,
        'steps': [
            ('Параграф <p>Hi</p>', '<p>Hi</p>', 15),
            ('Ссылка на example.com', '<ahref="https://example.com">Link</a>', 20),
            ('Заголовок h1', '<h1>Title</h1>', 15),
        ],
    },
]

ACHIEVEMENTS = [
    (1, 'Первые шаги', 'Прочитайте 1 статью', '📖', 'articles_read', 1),
    (2, 'Книжный червь', 'Прочитайте 5 статей', '📚', 'articles_read', 5),
    (3, 'Эрудит', 'Прочитайте 10 статей', '🎓', 'articles_read', 10),
    (4, 'Тестировщик', 'Пройдите 1 тест', '✅', 'tests_passed', 1),
    (5, 'Марафонец', 'Пройдите 5 тестов', '🏃', 'tests_passed', 5),
    (6, 'Отличник', 'Наберите 80% в тесте', '🏆', 'score_threshold', 80),
    (7, 'Перфекционист', 'Наберите 100% в тесте', '💯', 'score_threshold', 100),
]


def seed_data(conn: sqlite3.Connection):
    c = conn.cursor()

    c.executemany(
        'INSERT INTO difficulty_levels (level_id, level_name, level_value, description) VALUES (?, ?, ?, ?)',
        [(1, 'Начальный', 1, 'Для новичков'), (2, 'Средний', 2, 'Базовые знания'), (3, 'Продвинутый', 3, 'Для опытных')],
    )
    c.executemany('INSERT INTO categories (category_id, name, description) VALUES (?, ?, ?)', CATEGORIES)
    c.executemany(
        'INSERT INTO progress_types (type_id, type_name, description) VALUES (?, ?, ?)',
        [(1, 'article_read', 'Прочитана статья'), (2, 'test_completed', 'Пройден тест')],
    )
    c.executemany(
        'INSERT INTO question_types (type_id, type_name, description) VALUES (?, ?, ?)',
        [(1, 'single_choice', 'Один правильный ответ'), (2, 'multiple_choice', 'Несколько правильных ответов')],
    )
    c.executemany(
        'INSERT INTO achievements (achievement_id, name, description, icon, condition_type, condition_value) VALUES (?, ?, ?, ?, ?, ?)',
        ACHIEVEMENTS,
    )

    users = [
        (1, 'admin', 'admin@example.com', ADMIN_HASH),
        (2, 'ivanov', 'ivanov@mail.ru', STUDENT_HASH),
        (3, 'petrova', 'petrova@mail.ru', STUDENT_HASH),
        (4, 'sidorov', 'sidorov@mail.ru', STUDENT_HASH),
        (5, 'kozlova', 'kozlova@mail.ru', STUDENT_HASH),
        (6, 'smirnov', 'smirnov@mail.ru', STUDENT_HASH),
        (7, 'volkova', 'volkova@mail.ru', STUDENT_HASH),
        (8, 'novikov', 'novikov@mail.ru', STUDENT_HASH),
    ]
    c.executemany(
        'INSERT INTO users (user_id, username, email, password_hash, is_active) VALUES (?, ?, ?, ?, 1)',
        users,
    )
    c.execute('INSERT INTO admins (admin_id, user_id, is_active) VALUES (1, 1, 1)')

    for i, (title, content, cat, level, mins) in enumerate(ARTICLES, start=1):
        c.execute(
            'INSERT INTO articles (article_id, title, content, category_id, author_id, difficulty_level_id, reading_time_minutes, is_published) VALUES (?, ?, ?, ?, 1, ?, ?, 1)',
            (i, title, content, cat, level, mins),
        )

    test_id = 0
    question_id = 0
    option_id = 0

    for quiz in QUIZ_TESTS:
        test_id += 1
        points_per_q = 10
        max_score = len(quiz['questions']) * points_per_q
        c.execute(
            'INSERT INTO tests (test_id, title, description, category_id, difficulty_level_id, max_score, time_limit_minutes, is_active) VALUES (?, ?, ?, ?, ?, ?, ?, 1)',
            (test_id, quiz['title'], quiz['description'], quiz['category_id'], quiz['level_id'], max_score, quiz['time']),
        )
        for order, (qtext, options, correct_idx) in enumerate(quiz['questions'], start=1):
            question_id += 1
            c.execute(
                'INSERT INTO test_questions (question_id, test_id, question_text, question_type_id, points, display_order) VALUES (?, ?, ?, 1, ?, ?)',
                (question_id, test_id, qtext, points_per_q, order),
            )
            for oorder, opt in enumerate(options):
                option_id += 1
                c.execute(
                    'INSERT INTO question_options (option_id, question_id, option_text, is_correct, display_order) VALUES (?, ?, ?, ?, ?)',
                    (option_id, question_id, opt, 1 if oorder == correct_idx else 0, oorder + 1),
                )

    for coding in CODING_TESTS:
        test_id += 1
        max_score = sum(s[2] for s in coding['steps'])
        c.execute(
            'INSERT INTO tests (test_id, title, description, category_id, difficulty_level_id, max_score, time_limit_minutes, is_active) VALUES (?, ?, ?, ?, ?, ?, ?, 1)',
            (test_id, coding['title'], coding['description'], coding['category_id'], coding['level_id'], max_score, coding['time']),
        )
        for step_num, (desc, code, pts) in enumerate(coding['steps'], start=1):
            c.execute(
                'INSERT INTO coding_challenges (test_id, step_number, description, expected_code, points) VALUES (?, ?, ?, ?, ?)',
                (test_id, step_num, desc, code, pts),
            )

    progress_id = 0
    for user_id in (2, 3, 4):
        for article_id in range(1, 4 + user_id):
            progress_id += 1
            c.execute(
                'INSERT INTO learning_progress (progress_id, user_id, article_id, progress_type_id) VALUES (?, ?, ?, 1)',
                (progress_id, user_id, article_id),
            )

    result_id = 0
    for user_id, completed_tests in ((2, [1, 2]), (3, [1]), (4, [1, 2, 3])):
        for tid in completed_tests:
            progress_id += 1
            c.execute(
                'INSERT INTO learning_progress (progress_id, user_id, test_id, progress_type_id, score) VALUES (?, ?, ?, 2, ?)',
                (progress_id, user_id, tid, 80),
            )
            result_id += 1
            c.execute(
                'INSERT INTO test_results (result_id, user_id, test_id, score, max_score, time_spent_seconds) VALUES (?, ?, ?, ?, ?, ?)',
                (result_id, user_id, tid, 40, 50, 600),
            )

    c.executemany(
        'INSERT INTO user_achievements (user_id, achievement_id) VALUES (?, ?)',
        [(2, 1), (2, 2), (2, 4), (3, 1), (3, 4), (4, 1)],
    )

    conn.commit()


def reset_database(db_path: Optional[Path] = None) -> Path:
    db_path = Path(db_path or DEFAULT_DB_PATH)
    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA_PATH.read_text(encoding='utf-8'))
    seed_data(conn)
    conn.close()
    return db_path


if __name__ == '__main__':
    path = reset_database()
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    for table, label in [
        ('users', 'пользователей'),
        ('articles', 'статей'),
        ('tests', 'тестов'),
        ('test_questions', 'вопросов'),
        ('coding_challenges', 'coding-заданий'),
    ]:
        cur.execute(f'SELECT COUNT(*) FROM {table}')
        print(f'{label}: {cur.fetchone()[0]}')
    conn.close()
    print(f'OK: demo data loaded -> {path}')
