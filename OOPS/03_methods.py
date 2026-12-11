class Student:
    school_name = "ABC School"
    student_count = 0

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.student_count+=1

    def display(self):
        print(f'Name: {self.name}')
        print(f'Marks: {self.marks}')
        print(f'School Name: {Student.school_name}')
        print()

    @classmethod
    def change_school(cls,scl_name):
        cls.school_name=scl_name

    @staticmethod
    def is_pass(mark):
        return mark>=40

def main():
    s1=Student('Irfan',100)
    s2=Student('abc',30)

    s1.display()
    s2.display()

    Student.change_school('XYZ School')

    print(Student.is_pass(s1.marks))
    print(Student.is_pass(s2.marks))

    s1.display()
    s2.display()

if __name__=="__main__":
    main()
    

