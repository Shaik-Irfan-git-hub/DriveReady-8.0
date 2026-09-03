from abc import ABC,abstractmethod
class User(ABC):
    __id_count=0
    __total_users=0

    def __init__(self,name=None,contact_info=None):
        
        self._name=name
        self._contact_info=contact_info

        User.__total_users+=1
        User.__id_count+=1

        self.__user_id="U-"+str(User.__id_count)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,new_name):
        self._name=new_name

    @property
    def user_id(self):
        return self.__user_id

    @property
    def contact_info(self):
        return self._contact_info

    @contact_info.setter
    def contact_info(self,new_contact):
        self._contact_info=new_contact

    @classmethod
    def get_total_users(cls):
        return cls.__total_users

    @abstractmethod
    def display_dashboard(self):
        pass

    @abstractmethod
    def can_borrow_books(self):
        pass


# users -> members and librarians




    

