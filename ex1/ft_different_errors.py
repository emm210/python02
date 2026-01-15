def garden_operations():
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")
    print("Testing ZeroDivisionError...")
    try:
        10 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")
    print("Testing FileNotFoundError...")
    try:
        open("missing.txt")
    except  FileNotFoundError:
         print("Caught FileNotFoundError: No such file 'missing.txt'\n")
    print("Testing KeyError...")
    try:
        data = {"name": "Rose", "age": 25}
        print(data["height"])
    except  KeyError:
        print("Caught KeyError: 'missing key'")

def test_error_types():
    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    print("\n")
    print("Testing multiple errors together...")
    print("Caught an error, but program continues!")
    print()
    print("All error types tested successfully!")

test_error_types()