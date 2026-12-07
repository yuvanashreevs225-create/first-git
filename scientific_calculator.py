
import math


def display_menu():
    print("\n" + "=" * 40)
    print("       PYTHON SCIENTIFIC CALCULATOR")
    print("=" * 40)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Square")
    print("9. Factorial")
    print("10. Percentage")
    print("11. Sine")
    print("12. Cosine")
    print("13. Tangent")
    print("14. Logarithm (base 10)")
    print("15. Exit")
    print("=" * 40)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    while True:
        display_menu()

        try:
            choice = int(input("Enter your choice (1-15): "))

            if choice == 15:
                print("Thank you for using the calculator!")
                break

            if choice < 1 or choice > 15:
                print("Invalid choice! Select between 1 and 15.")
                continue

            if choice in [1, 2, 3, 4, 5, 6, 10]:
                num1 = get_number("Enter first number: ")
                num2 = get_number("Enter second number: ")

                if choice == 1:
                    result = num1 + num2

                elif choice == 2:
                    result = num1 - num2

                elif choice == 3:
                    result = num1 * num2

                elif choice == 4:
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                        continue
                    result = num1 / num2

                elif choice == 5:
                    if num2 == 0:
                        print("Error: Modulus by zero is not allowed.")
                        continue
                    result = num1 % num2

                elif choice == 6:
                    result = num1 ** num2

                elif choice == 10:
                    result = (num1 * num2) / 100

                print("Result:", result)

            elif choice in [7, 8, 9, 14]:
                num = get_number("Enter a number: ")

                if choice == 7:
                    if num < 0:
                        print(
                            "Error: Cannot calculate real square root of a negative number.")
                        continue
                    result = math.sqrt(num)

                elif choice == 8:
                    result = num ** 2

                elif choice == 9:
                    if num < 0 or not num.is_integer():
                        print("Error: Factorial requires a non-negative integer.")
                        continue
                    result = math.factorial(int(num))

                elif choice == 14:
                    if num <= 0:
                        print("Error: Logarithm requires a positive number.")
                        continue
                    result = math.log10(num)

                print("Result:", result)

            elif choice in [11, 12, 13]:
                angle = get_number("Enter angle in degrees: ")
                radians = math.radians(angle)

                if choice == 11:
                    result = math.sin(radians)

                elif choice == 12:
                    result = math.cos(radians)

                elif choice == 13:
                    if math.isclose(math.cos(radians), 0, abs_tol=1e-12):
                        print("Error: Tangent is undefined for this angle.")
                        continue
                    result = math.tan(radians)

                print("Result:", result)

        except OverflowError:
            print("Error: Number is too large.")
        except ValueError:
            print("Invalid input! Please enter a valid choice.")


if __name__ == "__main__":
    calculator()
