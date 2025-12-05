groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Виктор",
        "surname": "Филатов",
        "exams": ["Математика", "ОС", "НС"],
        "marks": [3, 4, 3]
    },
    {
        "name": "Максим",
        "surname": "Каропов",
        "exams": ["ЗИП", "ИТЗО", "ГСО"],
        "marks": [4, 4, 3]
    },
    {
        "name": "Виталий",
        "surname": "Рогов",
        "exams": ["ИТП", "ТИД", "ОИБ"],
        "marks": [3, 3, 3]
    }
]

# Функция для вывода списка всех студентов в виде таблицы
def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

# Функция для фильтрации студентов по средней оценке
def filter_students(students, average):
    filtered = []
    for student in students:
        mark = sum(student["marks"]) / len(student["marks"])
        if mark >= average:
            filtered.append(student)
    return filtered

# Запрос порогового значения от пользователя
try:
    input = float(input("Введите пороговое значение среднего балла для фильтрации: "))
    filtered_list = filter_students(groupmates, input)
    if filtered_list:
        print("\nСтуденты со средним баллом выше", input, ":")
        print_students(filtered_list)
    else:
        print(f"\nНет студентов со средним баллом выше {input}.")
except ValueError:
    print("Ошибка: введено некорректное число.")