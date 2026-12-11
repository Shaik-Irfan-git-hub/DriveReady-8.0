from employee import Employee
from developer import Developer
from manager import Manager

from department import Department
def main():
    d1=Developer("Irfan",50000,"Python")
    d2=Developer("Arjun",10000,"Java")
    m1=Manager("mahesh",80000,10)
    print(m1)
    print(d1)

    print(d1.calculate_bonus())
    print(m1.calculate_bonus())

    print(d1>d2)

    dep1=Department("Software Development")
    dep1.add_employee(d1)
    dep1.add_employee(d2)
    dep1.add_employee(m1)

    dep1.display_employees()

    print(f"Employees: {Employee.employee_count}")

if __name__=="__main__":
    main()