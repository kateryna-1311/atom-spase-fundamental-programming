class Student:
    def __init__(self,name, surname, grade):
        
        self.name = name
        self.surname = surname
        self.grade = grade
    
class Student_Manager:
    def __init__(self):
        self.students_group = {}

    def add_student(self):
        print("Add students: \n")
        name = input("Enter your name: ")
        surname = input("Enter your surname: ")
        grade = float(input("Enter your grade: "))

        self.students_group[surname] = {
            'name': name, 
            'grade': grade
        }
        print(f"Student {surname, name} added ")
        
    def check_status(self):
        print("Check status: \n")
        surname = input("Enter surname to check status: ")
        if surname in self.students_group:
            data = self.students_group[surname]
            grade = data['grade']
            name = data['name']
            
            if grade >= 60:
                print(f"{surname, name} passed the exam")
            else:
                print(f"{surname, name} failed the exam")

    def show_group(self):
        print("Group: \n")
        for surname,data in self.students_group.items():
            name = data['name']
            grade = data['grade']
            print(f"Student {surname, name}, grade: {grade}.")
        
    def statistics(self):
        print(f"Statistics: \n")
        print(f"Number of students in the group: {len(self.students_group)} \n")

        all_grades = [data['grade'] for data in self.students_group.values()]
        average = sum(all_grades) / len(all_grades)
        print(f"Average score in group: {average} \n")

manage = Student_Manager()

while True:
    user_request = input("Enter what you would to do: \n 1. Add students to the group \n 2. Show group \n 3. Check status \n 4. Show statistic \n 5. Exit \n").capitalize()
    
    if not user_request:
        print("you didn’t enter anything, pls enter your request")

    if user_request == "Exit":
        break
    elif user_request == "Add students to the group":
        manage.add_student()
    elif user_request == "Show group":
        manage.show_group()
    elif user_request == "Check status":
        manage.check_status() 
    elif user_request == "Show statistic":
        manage.statistics()
    else:
        print("This option don't exist")    
