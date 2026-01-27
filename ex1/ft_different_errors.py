def garden_operations():
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")
    print("Testing ZeroDivisionError...")
    try:
        10 / 0
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")
    print("Testing FileNotFoundError...")
    try:
        filename = "missing.txt"
        open(filename)
    except FileNotFoundError:
        print(f"Caught FileNotFoundError: No such file '{filename}'\n")
    print("Testing KeyError...")
    try:
        data = {"name": "Rose", "age": 25}
        print(data["missing_plant"])
    except KeyError as e:
        print(f"Caught KeyError: {e}")


def test_error_types():
    garden_operations()
    print("\n")
    print("Testing multiple errors together...")
    try:
        open("data.txt")
    except (ValueError, FileNotFoundError, ZeroDivisionError, KeyError):
        print("Caught an error, but program continues!")
    print()


print("=== Garden Error Types Demo ===\n")
test_error_types()
print("All error types tested successfully!")
