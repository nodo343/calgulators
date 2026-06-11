import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def get_number(prompt):
    while True:
        value = input(prompt)

        try:
            return float(value)
        except ValueError:
            print("შეცდომა: გთხოვთ შეიყვანოთ სწორი რიცხვი.")


def get_operation():
    valid_operations = ["+", "-", "*", "/"]

    while True:
        operation = input("აირჩიეთ ოპერაცია (+, -, *, /): ")

        if operation in valid_operations:
            return operation

        print("შეცდომა: ოპერაცია უნდა იყოს ერთ-ერთი: +, -, *, /")


def calculate(first_number, second_number, operation):
    if operation == "+":
        return first_number + second_number

    if operation == "-":
        return first_number - second_number

    if operation == "*":
        return first_number * second_number

    if second_number == 0:
        raise ZeroDivisionError("ნულზე გაყოფა შეუძლებელია.")

    return first_number / second_number


def ask_continue():
    while True:
        answer = input("გსურთ კიდევ ერთი გამოთვლა? (ი/ნ): ").strip().lower()
        if answer in ["ი", "y", "დიახ", "yes"]:
            return True
        if answer in ["ნ", "n", "არა", "no"]:
            return False
        print("გთხოვთ მიპასუხოთ 'ი' ან 'ნ'.")


def main():
    print("მარტივი კალკულატორი")
    print("------------------")

    while True:
        first_number = get_number("შეიყვანეთ პირველი რიცხვი: ")
        second_number = get_number("შეიყვანეთ მეორე რიცხვი: ")
        operation = get_operation()

        try:
            result = calculate(first_number, second_number, operation)
            print(f"შედეგი: {first_number} {operation} {second_number} = {result}")
        except ZeroDivisionError as error:
            print(f"შეცდომა: {error}")

        if not ask_continue():
            print("კალკულატორი დასრულდა.")
            break


if __name__ == "__main__":
    main()

