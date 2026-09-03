class Student:
    college_name="Aditya Institute of Technology"
    total_students=0
    pass_mark=35
    max_subjects=5

    def __init__(self,roll_number,name,branch):
        self.name=name
        self.__roll_number=roll_number
        self._branch=branch
        self.__marks={}
        Student.total_students+=1

    #roll_number
    @property
    def roll_number(self):
        return self.__roll_number

    def add_marks(self,subject,mark):
        if not isinstance(mark,(int , float)):
            raise TypeError (f"Mark must be number")
        if mark<0 or mark>100:
            raise ValueError (f"Mark must be between 0 and 100,	got {mark}")
        if subject in self.__marks:
            self.__marks[subject]=mark
        
        
        else:
            if len(self.__marks)>=Student.max_subjects:
                raise ValueError("Maximum subject limit exceeded")
            self.__marks[subject]=mark

        
    def get_marks(self):
        return dict(self.__marks)

    @property
    def average(self):
        if len(self.__marks)==0:
            return 0.0
        else:
            return sum(self.__marks.values())/len(self.__marks)

    @property
    def grade(self):
        if self.average>=90:
            return "A+"
        elif self.average>=75:
            return "A"
        elif self.average>=60:
            return "B"
        elif self.average>=35:
            return "C"
        else:
            return "F"


    def has_passed(self):
        return all(mark>=Student.pass_mark for mark in self.__marks.values())

    def change_branch(self,new_branch):
        old_branch=self._branch
        self._branch=new_branch
        return f"{self.name} moved from {old_branch} to {new_branch}"

    @classmethod
    def get_total_students(cls):
        return f"Total students: {Student.total_students}"

    @staticmethod
    def is_valid_mark(mark):
        return isinstance(mark,(int,float)) and 0 <= mark <= 100

    def __str__(self):
        return f"Student[{self.__roll_number}] {self.name} | {self._branch}  Avg: {self.average:.2f} | Grade: {self.grade}"

def main():
    print(f"College: {Student.college_name}")

    

    s1=Student(101,"Ravi Kumar","CSE")
    s2=Student(102,"Anita Sharma","ECE")

    print(Student.get_total_students())

    s1.add_marks("Maths",92)
    s1.add_marks("Physics",88)
    s1.add_marks("Chemistry",76)

    s2.add_marks("Maths",23)
    s2.add_marks("Physics",30)

    print(s1)
    print(s2)

    print(s1.get_marks())

    print(f"s1 marks : {s1.has_passed()}")
    print(f"s2 marks : {s2.has_passed()}")

    print(s1.change_branch("IT"))

    print(f"is_valid_mark(105): {Student.is_valid_mark(105)}")

    try:
        s1.add_marks("Maths",150)
    except ValueError as e:
        print("Blocked (mark 150): ",e)

    try:
        s1.average=70
    except AttributeError as e:
        print("Blocked (write average): ",e)

    try:
        s1.roll_number=103
    except AttributeError as e:
        print("Blocked (write roll): ",e)

    print("Protected : ",s1._branch)
    print("private : ",s1.get_marks())


if __name__=="__main__":
    main()