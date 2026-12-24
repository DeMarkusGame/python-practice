def factorial_iter(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result

def factorial_rec(n):
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fib_rec(n):
    if n < 2:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a // gcd(a, b) * b

def is_coprime(a, b):
    return gcd(a, b) == 1

def reduce_fraction(num, den):
    g = gcd(num, den)
    return num // g, den // g

def digit_sum_rec(n):
    if n < 10:
        return n
    return n % 10 + digit_sum_rec(n // 10)

def reverse_number(n):
    r = 0
    while n > 0:
        r = r * 10 + n % 10
        n //= 10
    return r

def is_palindrome_number(n):
    return n == reverse_number(n)


if __name__ == "__main__":
    print("=== ЗАДАЧА 6 ===")
    for i in range(11):
        assert factorial_iter(i) == factorial_rec(i)
    print("Assert для factorial_iter та factorial_rec (0..10) пройдено успішно!")
    print("factorial_iter(0):", factorial_iter(0), "| очікуємо 1")
    print("factorial_rec(5):", factorial_rec(5), "| очікуємо 120")
    print("factorial_iter(10):", factorial_iter(10), "| очікуємо 3628800")
    print("fib_iter(0), fib_iter(1), fib_iter(7):", fib_iter(0), fib_iter(1), fib_iter(7), "| очікуємо 0 1 13")
    print("fib_iter(10), fib_rec(10):", fib_iter(10), fib_rec(10), "| очікуємо 55 55")
    print("fib_iter(20):", fib_iter(20), "| очікуємо 6765")
    print("fib_iter(35):", fib_iter(35))
    print("fib_rec(30):", fib_rec(30))
    print("fib_rec(35) (зачекайте пару секунд):", fib_rec(35))

    print("\n=== ЗАДАЧА 7 ===")
    print("gcd(12, 18):", gcd(12, 18), "| очікуємо 6")
    print("lcm(12, 18), lcm(4, 6):", lcm(12, 18), lcm(4, 6), "| очікуємо 36 12")
    print("is_coprime(7, 13), is_coprime(8, 9):", is_coprime(7, 13), is_coprime(8, 9), "| очікуємо True True")
    print("is_coprime(12, 18), is_coprime(8, 12):", is_coprime(12, 18), is_coprime(8, 12), "| очікуємо False False")
    print("reduce_fraction(12, 18):", reduce_fraction(12, 18), "| очікуємо (2, 3)")
    print("reduce_fraction(10, 25):", reduce_fraction(10, 25), "| очікуємо (2, 5)")
    print("reduce_fraction(7, 13):", reduce_fraction(7, 13), "| очікуємо (7, 13)")

    print("\n=== ЗАДАЧА 8 ===")
    print("digit_sum_rec(7), digit_sum_rec(10):", digit_sum_rec(7), digit_sum_rec(10), "| очікуємо 7 1")
    print("digit_sum_rec(50525):", digit_sum_rec(50525), "| очікуємо 17")
    print("digit_sum_rec(999):", digit_sum_rec(999), "| очікуємо 27")
    print("reverse_number(1230), reverse_number(5072):", reverse_number(1230), reverse_number(5072), "| очікуємо 321 2705")
    print("is_palindrome_number(12321), (1221), (7):", is_palindrome_number(12321), is_palindrome_number(1221), is_palindrome_number(7), "| очікуємо True True True")
    print("is_palindrome_number(1234), (10):", is_palindrome_number(1234), is_palindrome_number(10), "| очікуємо False False")