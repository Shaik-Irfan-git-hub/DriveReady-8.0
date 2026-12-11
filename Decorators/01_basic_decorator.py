def decorator(func):
    def wrapper():
        print("Before exceution")
        func()
        print("After exceution")
        print()
    return wrapper

@decorator
def login():
    print("User login ")

@decorator
def register():
    print("User registered")

@decorator
def dashborad():
    print("User dashborad")

login()
register()
dashborad()