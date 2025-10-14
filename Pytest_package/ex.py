def deco_func(func):
    def inner_func (*args, **kwargs):   #*args variable number of positional arguments, **kwargs is keyword arguments
        print("Good morning")
        func(*args, **kwargs)
    return inner_func()

@deco_func
def addition(a,b):
    print("Addition is:", a+b)
addition(10,20)