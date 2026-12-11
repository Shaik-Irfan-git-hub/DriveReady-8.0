import time

def timer(func):
    def wrapper(*args, **kwargs):
        start=time.time()
        result=func(*args, **kwargs)
        end=time.time()
        print(f"Execution time: {end-start:.2f} seconds")
        return result
    return wrapper


@timer
def add(a, b):
    time.sleep(1)
    return a + b

print(add(10, 20))
print(add(50, 70))