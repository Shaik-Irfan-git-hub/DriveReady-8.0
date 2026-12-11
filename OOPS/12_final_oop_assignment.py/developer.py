from employee import Employee

class Developer(Employee):
    def __init__(self, name, salary,programming_languages):
        super().__init__(name, salary)
        self.programming_languages=programming_languages

    def calculate_bonus(self):
        return self.salary*10/100

    def display(self):
        super().display()
        print(f"Programming languages: {self.programming_languages}")
        
    
