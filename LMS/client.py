from user import *
from member import *
from librarian import *

def main():
    m1=Member("Irfan",1234567890)
    print(m1.name)
    print(m1.user_id)
    print(User.get_total_users())


if __name__=="__main__":
    main()