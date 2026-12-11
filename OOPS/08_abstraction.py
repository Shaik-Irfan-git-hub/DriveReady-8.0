from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    @abstractmethod
    def calculate_bonus(self): 
        pass
    def display(self):
        print(f'Name: {self.name}')
        print(f'Salary: {self.salary}')

class Developer(Employee):
    def calculate_bonus(self):
        return self.salary*0.10

class Manager(Employee):
    def calculate_bonus(self):
        return self.salary*0.20
        

def main():
    developer = Developer("Irfan", 50000)
    manager = Manager("Ramesh", 80000)

    developer.display()
    print("Bonus:", developer.calculate_bonus())

    print()

    manager.display()
    print("Bonus:", manager.calculate_bonus())

    # Test whether abstract Employee can be instantiated
    employee = Employee("Test", 50000)


if __name__ == "__main__":
    main()