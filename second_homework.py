from collections import deque 

class Employee:
    def __init__(self, name, department, salary, monthly_salaries):
        self.name = name
        self.department = department
        self.salary = salary
        self.monthly_salaries = monthly_salaries
        self.tasks = deque()
        
class Business_Resource_Manager:
    def __init__(self):
        self.employees = [
            Employee("Den", "IT", 45000, [45000, 45000, 48000]),
            Employee("Mary", "Marketing", 32000, [32000, 32000, 32000]),
            Employee("Andew", "IT", 55000,[55000, 55000, 55000])
        ]
    
    def show_employees(self):
        print("--- Employees ---")
        for emp in self.employees:
            tasks_list = list(emp.tasks)
            print(f"Name: {emp.name} | Department: {emp.department} | Salary: {emp.salary} | Tasks: {tasks_list} ")
    
    def add_employees(self, employee):
        if any(emp.name == employee.name for emp in self.employees):
            return "This employee already added"
        else:
            self.employees.append(employee)
            return f"Employee {employee.name} added" 
    
    def remove_employees(self, employee):
        for emp in self.employees:
            if emp.name == employee:
                self.employees.remove(emp)
                return f"Employee {employee} removed"
        return "Employee not found"

    def add_task(self, employee_name, task):
        for emp in self.employees:
            if emp.name == employee_name:
                emp.tasks.append(task)
                return f"Task '{task}' assigned to {employee_name}"
        return "Employee not found"
    
    def process_task(self, employee_name):
        for emp in self.employees:
            if emp.name == employee_name:
                if emp.tasks:
                    task = emp.tasks.popleft() 
                    return f"Task '{task}' first in the queue {employee_name}"
                return f"{employee_name} has no tasks."
        return "Employee not found."
    
    def sort_by_salary(self, reverse=True):
        self.employees.sort(key=lambda emp: emp.salary, reverse=reverse)
        return "Employees sorted by salary."
manage = Business_Resource_Manager()

while True:
    user_request = input("Enter what you would to do: \n 1.Add employee \n 2.Remove employee  \n 3.Show employees \n 4.Add task \n 5.Queue tasks\n 6.Sort by salary \n 7.Exit \n").capitalize()
    if not user_request:
        print("you didn’t enter anything, pls enter your request")
    if user_request in ("7","Exit"):
        break
    elif user_request in ("1", "Add employee"):
        name = input("Enter name: ")
        dept = input("Enter department: ")
        try:
            salary = int(input("Enter salary: "))
            new_emp = Employee(name, dept, salary, [])
            print(manage.add_employees(new_emp))
        except ValueError:
            print("Error: Salary must be a number!")
    elif user_request in ("2", "Remove employee"):
        remove_emp = input("Enter the name of employee to remove: ").capitalize()
        print(manage.remove_employees(remove_emp))
    elif user_request in ("3", "Show employees"):
        manage.show_employees() 
    elif user_request in ("4", "Add task"):
        name = input("Enter employee name: ").capitalize()
        task = input("Enter task description: ")
        print(manage.add_task(name, task))
    elif user_request in ("5", "Queue tasks"):
        name = input("Enter employee name to show queue: ").capitalize()
        print(manage.process_task(name))
    elif user_request in ("6", "Sort by salary"):
        print(manage.sort_by_salary())
        manage.show_employees()
    else:
        print("This option don't exist")