def check_plant_health(plant_name, water_level, sunlight_hours) -> str:
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")
    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    if water_level < 1:
        raise ValueError(f"Water level {water_level} "
                         f"must be a positive number (min 1)")
    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    if sunlight_hours > 12:
        raise ValueError(f"Sunlight hours {sunlight_hours} "
                         f"is too high (max 12)")
    else:
        return f"Plant '{plant_name}' is healthy!\n"


def test_plant_checks() -> None:
    print("Testing good values...")
    try:
        success_message = check_plant_health("tomato", 8, 10)
    except ValueError as e:
        print(f"Error {e}")
    else:
        print(success_message)
    print("Testing empty plant name...")
    try:
        check_plant_health(None, 8, 10)
    except ValueError as e:
        print(f"Error: {e}\n")
    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 10)
    except ValueError as e:
        print(f"Error: {e}\n")
    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 8, 0)
    except ValueError as e:
        print(f"Error: {e}\n")


print("=== Garden Plant Health Checker ===\n")
test_plant_checks()
print("All error raising tests completed!")
