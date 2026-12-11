

class Department:
    def __init__(self,name):
        self.name=name
        self.employees=[]

    def add_employee(self,employee):
        self.employees.append(employee)

    def display_employees(self):
        for employee in self.employees:
            employee.display()
            print()