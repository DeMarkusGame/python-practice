def gcd(a, b):
    """Найбільший спільний дільник."""
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Найменше спільне кратне."""
    return a // gcd(a, b) * b

def is_prime(n):
    """Перевірка, чи є число простим."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def factorial(n):
    """Обчислення факторіалу числа."""
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result

def divide(a, b):
    """Ділення двох чисел. Повертає None при діленні на нуль."""
    if b == 0:
        return None
    return a / b
