import time
import timeit


def funcA():
    time.sleep(1.5)

def funcB():
    time.sleep(0.5)


def time_function(func):
    start = timeit.default_timer()
    func()
    end = timeit.default_timer()
    print(f"{func.__name__} took {end - start} to finish!")

time_function(funcA)
time_function(funcB)