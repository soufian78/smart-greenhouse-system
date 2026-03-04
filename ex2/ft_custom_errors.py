class GardenError(Exception):
    """Base class for all garden-related errors."""
    pass


class PlantError(GardenError):
    """Error raised when a plant has a health problem."""
    pass


class WaterError(GardenError):
    """Error raised when there is not enough water."""
    pass


def health(health):
    """Raise PlantError if the plant health is zero or less."""
    if health <= 0:
        raise PlantError("The tomato plant is wilting!")
    return "Plant is healthy"


def grow(mount):
    """Raise WaterError if the water amount is less than 5."""
    if mount < 5:
        raise WaterError("Not enough water in the tank!")
    return "watering succesfully"


def test_errors():
    """Run tests to show how custom garden errors are raised and caught."""
    print("=== Custom Garden Errors Demo ===")
    print()
    try:
        print("Testing PlantError...")
        health(0)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print()
    try:
        print("Testing WaterError...")
        grow(1)
    except WaterError as i:
        print(f"Caught WaterError: {i}")
        print()
    try:
        print("Testing catching all garden errors...")
        health(-2)
    except GardenError as p:
        print(f"Caught a garden error: {p}")
    try:
        grow(1)
    except GardenError as w:
        print(f"Caught a garden error: {w}")
    print()
    print("All custom error types work correctly!")


test_errors()
