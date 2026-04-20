# DANE
data = [
    {
        "id": 1,
        "name": "Jan",
        "surname": "Kowalski",
        "birth_date": "2007-05-12",
        "math": [4, 5, 3],
        "polish": [3, 4],
        "english": [5, 5, 4]
    },
    {
        "id": 2,
        "name": "Anna",
        "surname": "Nowak",
        "birth_date": "2006-11-20",
        "math": [5, 5],
        "polish": [4, 4],
        "english": [3, 4]
    }
]


# FUNKCJA POMOCNICZA
def average(grades):
    if not grades:
        return None
    return sum(grades) / len(grades)


# 1
def find_user_by_id(data, user_id):
    for user in data:
        if user["id"] == user_id:
            return user
    return None


# 0
def add_or_remove_grades(data):
    user_id = int(input("ID ucznia: "))
    subject = input("Przedmiot (math/polish/english): ")
    action = input("add/remove: ")

    user = find_user_by_id(data, user_id)

    if not user:
        print("Nie ma takiego ucznia")
        return

    if action == "add":
        grade = int(input("Ocena: "))
        user[subject].append(grade)
        print("Dodano")
    elif action == "remove":
        if user[subject]:
            user[subject].pop()
            print("Usunieto")
        else:
            print("Brak ocen")


# 2
def find_users_by_name(data, name):
    result = []
    for user in data:
        if user["name"] and user["name"].lower() == name.lower():
            result.append(user)
    return result


# 3
def delete_user_by_id(data, user_id):
    for i in range(len(data)):
        if data[i]["id"] == user_id:
            data.pop(i)
            return True
    return False


# 4
def update_user_name(data, user_id, new_name):
    user = find_user_by_id(data, user_id)
    if user:
        user["name"] = new_name
        return True
    return False


# 5
def update_user_surname(data, user_id, new_surname):
    user = find_user_by_id(data, user_id)
    if user:
        user["surname"] = new_surname
        return True
    return False


# 6
def update_user_birth_date(data, user_id, new_birth_date):
    user = find_user_by_id(data, user_id)
    if user:
        user["birth_date"] = new_birth_date
        return True
    return False


# 7
def is_name_taken(data, name, surname):
    for user in data:
        if user["name"] == name and user["surname"] == surname:
            return True
    return False


# 8
def show_one_user(user):
    if not user:
        print("Nie znaleziono")
        return

    print("\n--- UCZEN ---")
    print("ID:", user["id"])
    print("Imie:", user["name"])
    print("Nazwisko:", user["surname"])
    print("Data ur.:", user["birth_date"])
    print("Matma:", user["math"])
    print("Polski:", user["polish"])
    print("Angielski:", user["english"])


# 9
def count_all_users(data):
    return len(data)


# 10
def count_users_with_missing_name(data):
    count = 0
    for user in data:
        if not user["name"]:
            count += 1
    return count


# 11
def average_math_for_user(user):
    return average(user["math"])


# 12
def average_polish_for_user(user):
    return average(user["polish"])


# 13
def average_english_for_user(user):
    return average(user["english"])


# 14
def overall_average_for_user(user):
    all_grades = user["math"] + user["polish"] + user["english"]
    return average(all_grades)


# 15
def best_student_in_subject(data, subject):
    best = None
    best_avg = 0

    for user in data:
        avg = average(user.get(subject, []))
        if avg and avg > best_avg:
            best_avg = avg
            best = user

    return best


# 16
def subject_average_for_all_users(data, subject):
    all_grades = []

    for user in data:
        all_grades += user.get(subject, [])

    return average(all_grades)


# MENU
while True:
    print("\n1. Pokaz ucznia")
    print("2. Dodaj/usun ocene")
    print("3. Usun ucznia")
    print("4. Zmien imie")
    print("5. Najlepszy uczen z przedmiotu")
    print("0. Wyjscie")

    choice = input("Wybierz: ")

    if choice == "1":
        uid = int(input("ID: "))
        user = find_user_by_id(data, uid)
        show_one_user(user)

    elif choice == "2":
        add_or_remove_grades(data)

    elif choice == "3":
        uid = int(input("ID: "))
        print(delete_user_by_id(data, uid))

    elif choice == "4":
        uid = int(input("ID: "))
        new_name = input("Nowe imie: ")
        print(update_user_name(data, uid, new_name))

    elif choice == "5":
        subject = input("Przedmiot: ")
        best = best_student_in_subject(data, subject)
        show_one_user(best)

    elif choice == "0":
        break
