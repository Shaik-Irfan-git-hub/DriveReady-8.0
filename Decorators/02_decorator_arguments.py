def decorator(func):
    def wrapper(*args,**kwargs):
        print("Starting execution")
        result=func(*args,**kwargs)
        print("Execution completed")
        return result
    return wrapper

@decorator
def multiply(a,b):
    print(a*b)


@decorator
def student(name,age):
    print(name,age)

multiply(10,20)
student("John",20)