tasks = []

def add_task(title):
    title = title.strip()
    if not title:
        return False
    tasks.append({"title": title, "done": False})
    return True

def list_tasks():
    return tasks

def complete_task(number):
    if not isinstance(number, int) or number < 1 or number > len(tasks):
        return False
    tasks[number - 1]["done"] = True
    return True

def delete_task(number):
    if not isinstance(number, int) or number < 1 or number > len(tasks):
        return False
    tasks.pop(number - 1)
    return True

def show_tasks():
    if not tasks:
        print("Список задач пуст.")
        return
    for number, task in enumerate(tasks, start=1):
        status = "Выполнена" if task["done"] else "Не выполнена"
        print(f"{number}. {task['title']} — {status}")

def read_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("ОШИБКА! Вы ввели не число. Попробуйте еще раз.") 
        return None

def menu():
    while True:
        print("\n=== МЕНЕДЖЕР ЗАДАЧ ПИТОН ===")
        print("1. Добавить задачу")
        print("2. Показать задачи")
        print("3. Отметить задачу выполненной")
        print("4. Удалить задачу")
        print("9. Помощь")
        print("0. Выход")
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            if add_task(input("Введите название задачи: ")):
                print("Задача добавлена.")
            else:
                print("Название задачи не может быть пустым.")
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            number = read_number("Введите номер задачи: ")
            print("Задача отмечена выполненной." if complete_task(number) else "Задача с таким номером не найдена.")
        elif choice == "4":
            number = read_number("Введите номер задачи: ")
            print("Задача удалена." if delete_task(number) else "Задача с таким номером не найдена.")
        elif choice == "9":
            print("\n--- СПРАВКА ---")
            print("1 - Добавить задачу в список")
            print("2 - Показать все текущие задачи")
            print("3 - Отметить задачу как выполненную")
            print("4 - Удалить задачу из списка")
            print("9 - Показать эту справку")
            print("0 - Выйти из программы")
            print("----------------\n")
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            print("Неизвестный пункт меню. Повторите ввод.")

if __name__ == "__main__":
    menu()
       