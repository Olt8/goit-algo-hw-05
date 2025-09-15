
from typing import Callable

def caching_fibonacci() -> Callable[[int], int]:
    """
    Function that caches fibonacci numbers.
    :return: function that calculates fibonacci number
    """
    cache = {0: 0, 1: 1 }
    def fibonacci(number: int) -> int:
        """
        Inner function that calculates fibonacci number, using cache when available.
        """
        if number in cache.keys():
            return cache[number]
        else:
            cache[number] = fibonacci(number-1) + fibonacci(number-2)
            return cache[number]
    return fibonacci


if __name__ == "__main__":
    fibo = caching_fibonacci()
    print(fibo(10))
    print(fibo(15))
