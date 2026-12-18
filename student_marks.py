# =====================================================
# PROJECT: Student Marks Manager (Basic Python Project)
# Concepts: list, dictionary, function, loop, if/else, input
# =====================================================

# STEP 1: Data store pannuradhu (list ullae dictionary)
students = [
    {"name": "Arun",    "city": "Chennai",    "tamil": 85, "english": 78, "maths": 92},
    {"name": "Priya",   "city": "Madurai",    "tamil": 90, "english": 88, "maths": 95},
    {"name": "Karthik", "city": "Coimbatore", "tamil": 60, "english": 55, "maths": 48},
    {"name": "Divya",   "city": "Chennai",    "tamil": 75, "english": 82, "maths": 70},
    {"name": "Ravi",    "city": "Trichy",     "tamil": 45, "english": 38, "maths": 52},
    {"name": "Meena",   "city": "Salem",      "tamil": 88, "english": 91, "maths": 79},
]


# STEP 2: Chinna chinna helper functions
def get_total(student):
    return student["tamil"] + student["english"] + student["maths"]


def get_result(student):
    # Ella subject-layum 40 or adhukku mela na Pass
    if student["tamil"] >= 40 and student["english"] >= 40 and student["maths"] >= 40:
        return "Pass"
    else:
        return "Fail"


def read_mark(subject):
    # Correct mark (0 to 100) varra varaikum thirumba keppom
    while True:
        try:
            mark = int(input(f"  {subject} mark (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("  Mark 0 to 100 kulla irukanum!")
        except ValueError:
            print("  Number mattum type pannunga!")


def print_row(student):
    print(f"{student['name']:<10} {student['city']:<12} "
          f"{student['tamil']:>5} {student['english']:>8} {student['maths']:>6} "
          f"{get_total(student):>7}   {get_result(student)}")


def print_header():
    print(f"{'Name':<10} {'City':<12} {'Tamil':>5} {'English':>8} {'Maths':>6} {'Total':>7}   Result")
    print("-" * 62)


# STEP 3: Menu-la varra ovvoru option-kum oru function
def view_all():
    if not students:
        print("Students yaarum illa.")
        return
    print_header()
    for student in students:
        print_row(student)


def add_student():
    name = input("  Name: ").strip()
    if name == "":
        print("Name kaali-ah irukka koodadhu!")
        return
    city = input("  City: ").strip()
    student = {
        "name": name,
        "city": city,
        "tamil": read_mark("Tamil"),
        "english": read_mark("English"),
        "maths": read_mark("Maths"),
    }
    students.append(student)
    print(f"{name} add aayitaanga!")


def search_student():
    name = input("  Yaarai thedanum? Name: ").strip().lower()
    found = False
    for student in students:
        if student["name"].lower() == name:
            if not found:
                print_header()
            print_row(student)
            found = True
    if not found:
        print("Andha peru-la yaarum illa.")


def rank_list():
    if not students:
        print("Students yaarum illa.")
        return
    ranked = sorted(students, key=get_total, reverse=True)
    print(f"{'Rank':<6}{'Name':<10}{'Total':>6}")
    print("-" * 22)
    for rank, student in enumerate(ranked, start=1):
        print(f"{rank:<6}{student['name']:<10}{get_total(student):>6}")


def show_topper():
    if not students:
        print("Students yaarum illa.")
        return
    topper = max(students, key=get_total)
    print(f"First rank: {topper['name']} ({get_total(topper)} marks)")


def delete_student():
    name = input("  Yaarai delete pannanum? Name: ").strip().lower()
    for student in students:
        if student["name"].lower() == name:
            students.remove(student)
            print(f"{student['name']} delete aayitaanga.")
            return
    print("Andha peru-la yaarum illa.")


# STEP 4: Main menu (program inga dhaan start aagum)
def main():
    while True:
        print("\n===== STUDENT MARKS MANAGER =====")
        print("1. Ella students-um paaru")
        print("2. Pudhu student add pannu")
        print("3. Student-ah search pannu")
        print("4. Rank list")
        print("5. Topper yaaru?")
        print("6. Student-ah delete pannu")
        print("7. Exit")

        choice = input("Unga choice (1-7): ").strip()

        if choice == "1":
            view_all()
        elif choice == "2":
            add_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            rank_list()
        elif choice == "5":
            show_topper()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            print("Nandri! Bye bye.")
            break
        else:
            print("Thappu choice. 1 to 7 kulla type pannunga.")


main()
