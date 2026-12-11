def logger(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result=func(*args, **kwargs)
        print("Function finished")
        return result
    return wrapper

@logger
def greet(name):
    return f"Hello, {name}"

@logger
def square(number):
    return number ** 2

print(greet("Irfan"))
print(square(3))