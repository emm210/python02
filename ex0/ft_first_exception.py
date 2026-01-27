def check_temperature(temp_str: str) -> None:
    try:
        temp = int(temp_str)
    except Exception:
        print(f"Error: '{temp_str}' is not a valid number")
    else:
        if temp < 0:
            print(f"Error: {temp}°C is too cold for plants (min 0°C)")
        elif temp > 40:
            print(f"Error: {temp}°C is too hot for plants (max 40°C)")
        else:
            print(f"Temperature {temp}°C is perfect for plants!")


def test_temperature_input() -> None:

    for i in range(1, 5):
        temp = input("Testing temperature: ")
        check_temperature(temp)
        print("\n")


print("=== Garden Temperature Checker ===\n")
test_temperature_input()
print("All tests completed - program didn't crash!")
