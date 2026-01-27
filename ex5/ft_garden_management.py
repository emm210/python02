class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant:
    def __init__(self, plant_name, water_level, sunlight_hours, water_in_tank):
        self.plant_name = plant_name
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours
        self.water_in_tank = water_in_tank


class GardenManager:
    def __init__(self):
        self.plants = []

    def add_plant(self, plant) -> None:
        try:
            if not plant.plant_name:
                raise ValueError("Plant name cannot be empty!")
        except ValueError as e:
            print(f"Error adding plant: {e}")
        else:
            self.plants.append(plant)
            print(f"Added {plant.plant_name} successfully")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                if plant.water_in_tank > 0:
                    print(f"Watering {plant.plant_name} - success")
                    plant.water_in_tank -= 1
                else:
                    raise WaterError("Not enough water in the tank!")
        except WaterError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant_health(self) -> None:
        for plant in self.plants:
            try:
                if not plant.plant_name:
                    raise ValueError("Plant name cannot be empty!")
                if plant.water_level > 10:
                    raise ValueError(
                        f"Water level {plant.water_level} is too high (max 10)"
                    )
                if plant.sunlight_hours < 2:
                    raise ValueError(
                        f"Sunlight hours {plant.sunlight_hours} "
                        f"is too low (min 2)"
                    )
                if plant.sunlight_hours > 12:
                    raise ValueError(
                        f"Sunlight hours {plant.sunlight_hours} "
                        f"is too high (max 12)"
                    )
            except ValueError as e:
                print(f"Error checking {plant.plant_name}: {e}")
            else:
                print(
                    f"{plant.plant_name}: healthy (water: "
                    f"{plant.water_level}, sun: {plant.sunlight_hours})"
                )

    def check_water_tank(self) -> None:
        for plant in self.plants:
            if plant.water_in_tank == 0:
                raise WaterError("Not enough water in tank")


def test_garden_management():
    p1 = Plant("tomato", 5, 8, 2)
    p2 = Plant("lettuce", 15, 8, 1)
    p3 = Plant("", 8, 10, 2)
    GM = GardenManager()
    print("Adding plants to garden...")
    GM.add_plant(p1)
    GM.add_plant(p2)
    GM.add_plant(p3)
    print()
    print("Watering plants...")
    GM.water_plants()
    print()
    print("Checking plant health...")
    GM.check_plant_health()
    print()
    print("Testing error recovery...")
    try:
        GM.check_water_tank()
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print("System recovered and continuing...\n")


print("=== Garden Management System ===\n")
test_garden_management()
print("Garden management system test complete!")
