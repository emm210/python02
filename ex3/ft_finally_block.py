class PlantError(Exception):
    pass


def water_plants(plant_list) -> None:
    print("Opening watering system")
    for plant in plant_list:
        if not plant:
            raise PlantError("Cannot water None - invalid plant!")
        print(f"Watering {plant}")


def test_watering_system() -> None:
    print("Testing normal watering...")
    plants = ["tomato", "lettuce", "carrots"]
    try:
        water_plants(plants)
    except PlantError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print("Watering completed successfully!\n")
    print("Testing with error...")
    plants = ["tomato", None]
    try:
        water_plants(plants)
    except PlantError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print()


print("=== Garden Watering System ===\n")
test_watering_system()
print("Cleanup always happens, even with errors!")
