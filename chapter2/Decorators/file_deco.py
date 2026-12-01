def my_decorator (fun):
    def wrapper():
          print("before function call")
          fun()
          print("after function call")
    return wrapper
@ my_decorator
def greet():
    print("welcome to python")
greet() 