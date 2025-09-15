"""
Створіть дві функції, що обчислюють значення певних алгебраїчних виразів. На екрані виведіть
таблицю значень цих функцій від -5 до 5 з кроком 0.5.
"""
from collections import namedtuple
def adding(a, b):
    """
    adding
    :param a:
    :param b:
    :return: Сума a, b
    """
    return a + b


def division(a, b):
    """
    division
    :param a:
    :param b:
    :return: Частка від ділення a на b
    """
    return ("Error: division by zero") if b == 0 else round(a / b, 2)


TabToPrint = namedtuple('Function', 'Result Arguments')
ELEMENT = -5
ELEM = -5
while ELEMENT < 5.5:
    while ELEM < 5.5:
        print("Adding:   ", TabToPrint(adding(ELEMENT, ELEM), (ELEMENT, ELEM)))
        print("Division: ", TabToPrint(division(ELEMENT, ELEM), (ELEMENT, ELEM)))
        ELEM += 0.5
    ELEMENT += 0.5
