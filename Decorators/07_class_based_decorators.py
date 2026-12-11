from functools import wraps
class Logger:
    def __init__(self,func):
        self.func=func
        wraps(func)(self)

    def __call__(self,*args,**kwargs):
        print("Function started")
        result=self.func(*args,**kwargs)
        print("Function completed")
        return result

@Logger
def greet(name):
    return f"Hello {name}"

print(greet("Irfan"))