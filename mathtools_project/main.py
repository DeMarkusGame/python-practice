from mathtools import gcd, lcm, is_prime, factorial, divide

MENU = """
1 — НСД і НСК
2 — Просте число?
3 — Факторіал
4 — Ділення
0 — Вихід
"""

def main():
    while True:
        print(MENU)
        choice = input("Оберіть пункт: ")
        if choice == "0":
            break
        elif choice == "1":
            a = int(input("Перше число: "))
            b = int(input("Друге число: "))
            print(f"НСД = {gcd(a, b)}, НСК = {lcm(a, b)}")
        elif choice == "2":
            n = int(input("Введіть число: "))
            print("просте" if is_prime(n) else "складене")
        elif choice == "3":
            n = int(input("Введіть число: "))
            print(factorial(n))
        elif choice == "4":
            a = float(input("Ділене: "))
            b = float(input("Дільник: "))
            result = divide(a, b)
            if result is None:
                print("Ділити на нуль не можна")
            else:
                print(result)
        else:
            print("Невідомий пункт меню")

if __name__ == "__main__":
    main()