class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print(f'name: {self.name}')
        print(f'salary: {self.salary}')


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language=programming_language

    def display(self):
        super().display()
        print(f'programming_language: {self.programming_language}')

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size=team_size

    def display(self):
        super().display()
        print(f'team_size: {self.team_size}')

def main():
    e1 = Employee("Ravi", 40000)
    d1 = Developer("Irfan", 60000, "Python")
    m1 = Manager("Ramesh", 80000, 10)

    print("Employee:")
    e1.display()

    print("\nDeveloper:")
    d1.display()

    print("\nManager:")
    m1.display()


if __name__ == "__main__":
    main()
