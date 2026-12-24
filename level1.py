def c_to_f(c):
    return c * 9 / 5 + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

def triangle_area(a, h):
    return a * h / 2

def rectangle_area(a, b):
    return a * b

def min_max(a, b, c):
    return min(a, b, c), max(a, b, c)

def min_max_manual(a, b, c):
    lo = a
    if b < lo:
        lo = b
    if c < lo:
        lo = c

    hi = a
    if b > hi:
        hi = b
    if c > hi:
        hi = c

    return lo, hi

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def primes_up_to(n):
    for k in range(2, n + 1):
        if is_prime(k):
            print(k, end=" ")
    print()

def count_primes(n):
    count = 0
    for k in range(2, n + 1):
        if is_prime(k):
            count += 1
    return count

def print_box(width, symbol="*", height=3):
    print(symbol * width)
    for _ in range(height - 2):
        print(symbol + " " * (width - 2) + symbol)
    if height > 1:
        print(symbol * width)

if __name__ == "__main__":
    print("=== ЗАДАЧА 1 ===")
    print("c_to_f(100):", c_to_f(100), "| очікуємо 212.0")
    print("c_to_f(-40):", c_to_f(-40), "| очікуємо -40.0")
    print("c_to_f(0):", c_to_f(0), "| очікуємо 32.0")
    print("c_to_f(37):", c_to_f(37), "| очікуємо 98.6")

    print("f_to_c(c_to_f(25)):", f_to_c(c_to_f(25)), "| очікуємо 25.0")


    print("\n=== ЗАДАЧА 2 ===")
    print("triangle_area(6, 4):", triangle_area(6, 4), "| очікуємо 12.0")
    print("triangle_area(10, 3):", triangle_area(10, 3), "| очікуємо 15.0")
    print("triangle_area(7, 2):", triangle_area(7, 2), "| очікуємо 7.0")

    print("rectangle_area(3, 5):", rectangle_area(3, 5), "| очікуємо 15")


    print("\n=== ЗАДАЧА 3 ===")
    print("min_max(4, 9, 2):", min_max(4, 9, 2), "| очікуємо (2, 9)")
    print("min_max(-5, -2, -9):", min_max(-5, -2, -9), "| очікуємо (-9, -2)")
    print("min_max(3, 3, 3):", min_max(3, 3, 3), "| очікуємо (3, 3)")

    print("min_max_manual(4, 9, 2):", min_max_manual(4, 9, 2), "| очікуємо (2, 9)")
    print("min_max_manual(-5, -2, -9):", min_max_manual(-5, -2, -9), "| очікуємо (-9, -2)")
    print("min_max_manual(3, 3, 3):", min_max_manual(3, 3, 3), "| очікуємо (3, 3)")


    print("\n=== ЗАДАЧА 4 ===")
    print("is_prime(0), is_prime(1):", is_prime(0), is_prime(1), "| очікуємо False False")
    print("is_prime(2):", is_prime(2), "| очікуємо True")
    print("is_prime(9), is_prime(15):", is_prime(9), is_prime(15), "| очікуємо False False")
    print("is_prime(17), is_prime(29):", is_prime(17), is_prime(29), "| очікуємо True True")
    print("primes_up_to(30):", end=" ")
    primes_up_to(30)

    print("count_primes(20):", count_primes(20), "| очікуємо 8")


    print("\n=== ЗАДАЧА 5 ===")
    print("print_box(4):")
    print_box(4)
    print('print_box(3, "#"):')
    print_box(3, "#")
    print("print_box(6):")
    print_box(6)
    print('print_box(5, "@", height=4):')
    print_box(5, "@", height=4)