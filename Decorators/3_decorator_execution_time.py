import time
def timer(func):
    def wrapper(*args, **kwargs):
        start=time.time()
        result1=func(*args, **kwargs)
        end=time.time()
        print(f"Execution time: {end - start:.2f} seconds")
        return result1

    return wrapper

@timer
def calculation():
    time.sleep(2)
    return 100

result = calculation()
print("Result:", result)