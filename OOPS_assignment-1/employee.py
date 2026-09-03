class employee:

    # Class(stati) members
    company_name="TechCorp Solutions"
    total_employee=0
    pf_percentage=12.0
    min_salary=15000
    max_salary=500000

    # Attributes
    def __init__(self,name,emp_id,department,salary,pan_number):
        self.name=name
        self._emp_id=emp_id
        self._department=department
        self.salary=salary
        self.__pan_number=pan_number

        
        employee.total_employee +=1

    @property
    def emp_id(self):
        return self._emp_id


    # get salary
    @property
    def salary(self):
        return self._salary

    #set salary
    @salary.setter
    def salary(self,new_salary):
        if not isinstance(new_salary, (int , float)):
            raise TypeError

        if(new_salary<employee.min_salary or new_salary>employee.max_salary):
            raise ValueError(f"Salary must be between {employee.min_salary} and {employee.max_salary}, got {new_salary}")
        else:
            self._salary=new_salary



    # display
    def __str__(self):
        return f"Employee[{self._emp_id}] {self.name} | {self._department} | Rs.{self._salary:,.2f}"





    def calculate_pf(self):
        return self.salary*self.pf_percentage/100

    def hike(self,percentage):
        if percentage>=0 and percentage<=50 :
            self.salary=self.salary*percentage/100+self.salary
            return f"After {percentage}% hike: {self.salary}"
            
        else:
            raise ValueError(f"hike percentage mustbe in between 0 and 50")

    
    def transfer_depart(self,new_dept):
        old_depart=self._department
        self._department=new_dept
        return f"{self.name} moved from {old_depart} to {self._department}"
    
    @classmethod
    def get_total_employee(cls):
        return cls.total_employee

    @staticmethod
    def is_valid_salary(amount):
        return isinstance(amount, (int,float)) and employee.min_salary<=amount<=employee.max_salary

    

def main():
    print(f"Company: {employee.company_name}\nEnployees before: {employee.total_employee}" )

    e1=employee('irfan',101,'Engineering',60000,'abcsje')
    e2=employee('nag',102,'Finance',80000,'qishdb')
    
    print(e1)
    print(e2)

    print(f"Employees after: {employee.total_employee}")

    print("PF for e1:",e1.calculate_pf())

    print(e1.hike(10))

    print(e1.transfer_depart("Data Science"))

    print(employee.is_valid_salary(9000))

    try:
        e1.salary=-10
    except ValueError as e:
        print("Blocked:", e)

    try:
        e1.emp_id = 200
    except AttributeError as e:
        print("Blocked:", e)

    print("Protected:", e1._department)
    print("Private:", e1._employee__pan_number)

if __name__=="__main__":
    main()

# _department uses a single underscore, which is only a convention.
# Python does not stop external access; it simply tells programmers
# that this attribute is intended for internal use.

# __pan_number uses double underscores, so Python performs name
# mangling and stores it as _Employee__pan_number. This helps prevent
# accidental access or name clashes, but it is not true security
# because it can still be accessed using the mangled name.
    















    
