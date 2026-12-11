def logger(func):
    def wrapper(*args):
        print("Function started")
        result=func(*args)
        print("Function finished")
        return result
    return wrapper


@logger
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Result:", result)