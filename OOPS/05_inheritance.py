class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display_person(self):
        print(f'Name: {self.name}')
        print(f'Age: {self.age}')

class Student(Person):
    def __init__(self,name,age,roll_number):
        super().__init__(name,age)
        self.roll_number=roll_number

    def display_student(self):
        print(f'Student name: {self.name}')
        print(f'Student age: {self.age}')
        print(f'Student roll_no. : {self.roll_number}')

class Teacher(Person):
    def __init__(self, name, age,subject):
        super().__init__(name, age)
        self.subject=subject

    def display_teacher(self):
        print(f'Teacher name: {self.name}')
        print(f'Teacher age: {self.age}')
        print(f'Teacher subject. : {self.subject}')

def main():
    s1 = Student("Irfan", 21, 101)
    t1 = Teacher("Ramesh", 40, "Python")

    print("Student Details:")
    s1.display_student()

    print("\nTeacher Details:")
    t1.display_teacher()

    print("\nInheritance Checks:")
    print(isinstance(s1, Student))
    print(isinstance(s1, Person))
    print(isinstance(t1, Teacher))
    print(isinstance(t1, Person))
    print(isinstance(t1, Student))


if __name__ == "__main__":
    main()
