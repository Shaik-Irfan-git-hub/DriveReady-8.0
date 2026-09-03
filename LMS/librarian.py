from user import *

class Librarian(User):

    def __init__(self,employee_no , name=None, contact_info=None):
        super().__init__(name, contact_info)
        self._employee_no=employee_no

    def display_dashboard(self):
        print("---Librarian Dashboard---")
        print(f"Name : {self.name}")
        print(f"Employee #: {self._employee_no}")

    def can_borrow_books(self):
        return True

    def add_new_book(self):
        pass

    def remove_book(self):
        pass

    