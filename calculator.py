print("Basic calculator")
def add(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total
def sub(*numbers):
    total = 0
    for n in numbers:
        total -= n
    return total
def mul(*numbers):
    total = 1
    for n in numbers:
        total *= n
    return total
def div(*numbers):
    total = 0
    for n in numbers:
        if n == 0:
            print("Error: Division by zero is not allowed.")
            break
        total //= n
    return total
while True:
    print("Operations")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")
    choice = input("Choose an option (1-5): ").strip()
    if choice == "5":
        print("Exiting...")
        break
    nums_text = input("Enter numbers separated by spaces (e.g., 1 2 3 4): ").strip()
    nums = [float(x) for x in nums_text.split()] if nums_text else []
    if not nums:
        print("No numbers entered. Try again.")
        continue
    if choice == "1":
        print("Result:", add(*nums))
    elif choice == "2":
        print("Result:", sub(*nums))
    elif choice == "3":
        print("Result:", mul(*nums))
    elif choice == "4":
        print("Result:", div(*nums))
    else:
        print("Invalid choice. Try again.")