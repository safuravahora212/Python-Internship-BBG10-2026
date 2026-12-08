import io
from contextlib import redirect_stdout

def shout(func):
    def wrapper():
        f = io.StringIO()
        with redirect_stdout(f):
            func()
        print(f.getvalue().upper(), end="")
    return wrapper

@shout
def greet():
    print("hello world")

greet()