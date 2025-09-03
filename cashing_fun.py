def fun_cache(func):
    cache = {}

    def wrapper(*args, **kwargs):
        nonlocal cache
        if args in cache:
            print("returning cashed value")
            return cache[args]
        else:
            print("Calculating value")
            ret = func(*args, **kwargs)
            cache[args] = ret
            return ret
        
    return wrapper

@fun_cache
def expensive_a_and_b(a, b):
    # Jättedyr att beräkna
    return a + b


print(expensive_a_and_b(1,2))
print(expensive_a_and_b(3,4))
print(expensive_a_and_b(1,2))
print(expensive_a_and_b(3,6))

