from abc import ABC,abstractmethod
class Employee(ABC):
    employee_count=0
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

        Employee.employee_count+=1

    @property
    def salary(self):
        return self.__salary
    
    @abstractmethod
    def calculate_bonus(self):
        pass

    def display(self):
        print(f"Name: {self.name}")
        print(f"salary: {self.__salary}")

    def __str__(self):
        return f"Name: {self.name} \nSalary: {self.__salary}"

    def __gt__(self, other):
        return self.salary>other.salary