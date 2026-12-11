class Employee:
    company = "TechCorp"
    employee_count = 0
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        Employee.employee_count+=1

    def display(self):
        print(f'Name: {self.name}')
        print(f'Salary: {self.salary}')
        print(f'Company: {self.company}')
        print()

def main():
    e1=Employee('Irfan',1000000)
    e2=Employee('abc',1000)
    e3=Employee('def',10000)

    e2.company = "NextGen"

    e1.display()
    e2.display()
    e3.display()

    print(f'Employee Count: {Employee.employee_count}')

    

if __name__=="__main__":
    main()



    