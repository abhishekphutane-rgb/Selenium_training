def outer(func):
    def wrapper (*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        func (*args, **kwargs)
    return wrapper()