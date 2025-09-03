import time
from functools import lru_cache

@lru_cache(maxsize=3)
def add(a,b):
    time.sleep(2)
    return a + b

print(add(1,2)) # [(1,2), None, None]
print(add(2,3)) # [(2,3),(1,2), None]
print(add(1,2)) # [(1,2),(2,3), None]
print(add(5,5)) # [(5,5),(1,2),(2,3)]
print(add(1,2)) # [(1,2),(5,5),(2,3)]
print(add(4,8)) # [(4,8),(1,2),(5,5)]
print(add(2,3))