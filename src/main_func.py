from math import *
from sympy import *


def p_one_nth_not_loaded_with_switch(failuare_rate: float, switch_failuare_rate: float, time: int, n: int) -> float:
    probability = ((n * failuare_rate/switch_failuare_rate + 1) * exp(-n* failuare_rate * time))\
        - (n * failuare_rate/switch_failuare_rate * exp(-1 * (switch_failuare_rate + n * failuare_rate) * time))

    if 0 <= probability <= 1:
        return probability
    else:
        return f'Что-то пошло не так, вероятность равна:{probability}' 


def p_one_nth_not_loaded(failuare_rate: float, time: int, n: int) -> float:
    probability = exp(-1 * n * failuare_rate * time) * (1 + n * failuare_rate * time)

    if 0 <= probability <= 1:
        return probability
    else:
        return f'Что-то пошло не так, вероятность равна:{probability}'


def p_one_nth_loaded(failuare_rate: float, time: int, n: int) -> float:
    probability = exp(-1 * n * failuare_rate * time) * (1 + n * (1 - exp(-1 * failuare_rate * time)))

    if 0 <= probability <= 1:
        return probability
    else:
        return f'Что-то пошло не так, вероятность равна:{probability}'


def p_two_third_not_loaded(failuare_rate: float, time: int) -> float:
    probability = exp(-3 * failuare_rate * time) * \
        (1 + 3 * failuare_rate * time + 4.5 * failuare_rate**2 * time**2)

    if 0 <= probability <= 1:
        return probability
    else:
        return f'Что-то пошло не так, вероятность равна:{probability}'


def p_two_third_loaded(failuare_rate: float, time: int) -> float:
    probability = exp(-3 * failuare_rate * time) * \
        (10 + 6 * exp(-2 * failuare_rate * time) - 15 * exp(failuare_rate * time))

    if 0 <= probability <= 1:
        return probability
    else:
        return f'Что-то пошло не так, вероятность равна:{probability}'

def fr_one_nth_not_loaded_with_switch( elements_failuare_rate: float, switch_failuare_rate: float, time: int, n: int) -> float:
    failuare_rate = (n * elements_failuare_rate * (n * elements_failuare_rate/switch_failuare_rate + 1) * \
                    (1 - exp(-switch_failuare_rate * time))) / (n * elements_failuare_rate/switch_failuare_rate\
                    * (1 - exp(-switch_failuare_rate * time)) + 1)

    if 0 <= failuare_rate:
        return failuare_rate
    else:
        return f'Что-то пошло не так, интенсивность отказов равна:{failuare_rate}'

def fr_one_nth_not_loaded(elements_failuare_rate: float, time: int, n: int) -> float:
    failuare_rate = (n**2 * elements_failuare_rate**2 * time)\
        / (1 + n * elements_failuare_rate * time)

    if 0 <= failuare_rate:
        return failuare_rate
    else:
        return f'Что-то пошло не так, интенсивность отказов равна:{failuare_rate}'

def fr_one_nth_loaded(elements_failuare_rate: float, time: int, n: int) -> float:
    failuare_rate = (n * elements_failuare_rate * (n + 1) * (1 - exp(-elements_failuare_rate * time)))\
        / (n * (1 - exp(-elements_failuare_rate * time)) + 1)

    if 0 <= failuare_rate:
        return failuare_rate
    else:
        return f'Что-то пошло не так, интенсивность отказов равна:{failuare_rate}'
    
def fr_two_third_not_loaded( elements_failuare_rate: float, time: int) -> float:
    failuare_rate = (27 * elements_failuare_rate**3 * time**2)\
        / (2 + 6 * elements_failuare_rate * time + 9 * elements_failuare_rate**2 * time**2)

    if 0 <= failuare_rate:
        return failuare_rate
    else:
        return f'Что-то пошло не так, интенсивность отказов равна:{failuare_rate}'
    
def fr_two_third_loaded( elements_failuare_rate: float, time: int) -> float:
    failuare_rate = (30 * elements_failuare_rate * (1 + exp(-2 * elements_failuare_rate * time)\
        - 2 * exp(-elements_failuare_rate * time)))\
        / (10 + 6 * exp(-2 * elements_failuare_rate * time)  - 15 * exp(-elements_failuare_rate * time))

    if 0 <= failuare_rate:
        return failuare_rate
    else:
        return f'Что-то пошло не так, интенсивность отказов равна:{failuare_rate}'
        

def re_one_nth_with_switch( failuare_rate: float, switch_failuare_rate: float, time: int, n: int) -> float:
    re = p_one_nth_not_loaded_with_switch(failuare_rate, switch_failuare_rate, time, n)\
        / p_one_nth_loaded(failuare_rate, time, n)
    if 0 <= re:
        return re
    else:
        return f'Что-то пошло не так, коэффициент эффективности резерва равен:{re}'

def re_two_third( failuare_rate: float, time: int) -> float:
    re = p_two_third_not_loaded(failuare_rate, time)\
        / p_two_third_loaded(failuare_rate, time)
    if 0 <= re:
        return re
    else:
        return f'Что-то пошло не так, коэффициент эффективности резерва равен:{re}'


