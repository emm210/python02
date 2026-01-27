class Plant:
    def __init__(self, plant_name, is_wilting, water_in_tank):
        self.plant_name = plant_name
        self.is_wilting = is_wilting
        self.water_in_tank = water_in_tank


class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def plant_is_wilting(self):
    if self.is_wilting:
        raise PlantError(f"The {self.plant_name} plant is wilting!")


def plant_needs_water(self):
    if self.water_in_tank == 0:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors():
    print("Testing PlantError...")
    p1 = Plant("tomato", True, 10)
    p2 = Plant("lettuce", False, 0)
    try:
        plant_is_wilting(p1)
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")
    print("Testing WaterError...")
    try:
        plant_needs_water(p2)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    try:
        plant_is_wilting(p1)
    except GardenError as e:
        print(f"Caught a garden error: {e}")
    try:
        plant_needs_water(p2)
    except GardenError as e:
        print(f"Caught a garden error: {e}")
    print()


print("=== Custom Garden Errors Demo ===\n")
test_custom_errors()
print("All custom error types work correctly!")
