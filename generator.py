from typing import Callable
import re

def generator_numbers(text:str):
    """
    Generator that finds all numbers in a given string and returns them as float
    :param text: String that contain the numbers in float format
    """
    for word in text.split():
        match = re.fullmatch(r'\d+(\.\d*)?', word)
        if match:
            yield float(match.group(0))


def sum_profit(text:str, func:Callable) -> float:
    """
    Calculates the sum of profit from given text and returns it as float
    :param text: string to get numbers of profits from
    :param func: function to generate the profit numbers from text
    :return: total profit as float
    """
    sum = 0.0
    for number in func(text):
        sum += number
    return sum


if __name__ == "__main__":
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")






