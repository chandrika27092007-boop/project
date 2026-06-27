from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memo(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_memo(n-1) + fibonacci_memo(n-2)

for i in range(10):
    print(fibonacci_memo(i), end=" ")
