def print_decorator( func ):    
    print(f"Starting {func.__name__}")
    func()
    print(f"Ending {func.__name__}")


def CalculateSalary(): # SRP = endast detta
    # på riktigt en beräkning
    return 100


def CalculateWhatever(): # SRP = endast detta
    # på riktigt en beräkning
    print("Starting something")
    x =  200 
    print("Ending something")
    return x

def CalculateHight():
    print("555")
    x = "Bananer"
    return x


salary =  print_decorator(CalculateSalary)
whatever =  print_decorator(CalculateWhatever)

# CalculateSalary()

  

