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