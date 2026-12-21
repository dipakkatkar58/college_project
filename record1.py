from collections import deque

students = {}
roll_numbers = set()
applications = deque()
search_history = []
linked_list = []

# Department Tree
department = {
    "College": ["IT", "Computer", "Mechanical"]
}

def add_student():
    roll = int(input("Roll No: "))
    if roll in roll_numbers:
        print("Roll already exists!")
        return
    name = input("Student Name: ")
    age = int(input("Age: "))
    dept = input("Department: ")
    students[roll] = {"name": name, "age": age,
                      "dept": dept, "marks": []}
    roll_numbers.add(roll)
    linked_list.append(roll)
    print("Student Added!")

def search_student():
    roll = int(input("Roll No: "))
    if roll in students:
        print(students[roll])
        search_history.append(roll)
    else:
        print("Not Found!")

def update_student():
    roll = int(input("Roll No: "))
    if roll in students:
        students[roll]["name"] = input("New Name: ")
        print("Updated!")
    else:
        print("Not Found!")

def delete_student():
    roll = int(input("Roll No: "))
    if roll in students:
        del students[roll]
        roll_numbers.remove(roll)
        print("Deleted!")

def result():
    roll = int(input("Roll No: "))
    if roll in students:
        marks = [float(input("Marks: ")) for _ in range(5)]
        students[roll]["marks"] = marks
        print("Total:", sum(marks), "/500")
        print("Percentage:", sum(marks)/5, "%")

while True:
    print("\n1.Add 2.Search 3.Update 4.Delete")
    print("5.Display 6.Result 7.Admission 8.Process")
    print("9.History 10.Linked List 11.Tree 0.Exit")
    ch = input("Choice: ")

    if ch == "1": add_student()
    elif ch == "2": search_student()
    elif ch == "3": update_student()
    elif ch == "4": delete_student()
    elif ch == "5": print(students)
    elif ch == "6": result()
    elif ch == "7":
        applications.append(input("Applicant: "))
    elif ch == "8":
        print(applications.popleft() if applications else "Empty")
    elif ch == "9": print(search_history)
    elif ch == "10": print(linked_list)
    elif ch == "11": print(department)
    elif ch == "0":
        print("Thank You!")
        break
    else: print("Invalid Choice!")