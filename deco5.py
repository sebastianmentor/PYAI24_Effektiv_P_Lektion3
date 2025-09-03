def print_decorator(func):

    def wrapper(*args, **kwargs):
        print(f"Starting {func.__name__}")
        ret = func(*args, **kwargs)
        print(f"Ending {func.__name__}")
        return ret
    
    return wrapper 


@print_decorator
def CalculateSalary(): # SRP = endast detta
    # på riktigt en beräkning
    return 100

@print_decorator
def CalculateWhatever(something = 0): # SRP = endast detta
    x =  200 + something
    print(x)
    return x


CalculateSalary()
CalculateWhatever()
CalculateSalary()
ret = CalculateWhatever(250)
print(f"{ret=}")