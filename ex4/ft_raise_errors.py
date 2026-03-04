def check_plant_health(plant_name, water_level, sunlight_hours):
    """Validate plant data and raise an error if any value is invalid."""
    if not plant_name:
        raise ValueError("Error: Plant name cannot be empty!")
    elif water_level > 10:
        raise ValueError(f"Error: Water level {water_level} "
                         "is too high (max 10)")
    elif water_level < 0:
        raise ValueError(f"Error: Water level {water_level} "
                         "is too low (min 0)")
    elif sunlight_hours > 12:
        raise ValueError(f"Error: Sunlight level {sunlight_hours} "
                         "is too high (max 12)")
    elif sunlight_hours < 2:
        raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                         "is too low (min 2)")
    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks():
    """Run tests to show how plant health errors are raised and caught."""
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")
    try:
        print(check_plant_health("tomato", 8, 9))
    except ValueError as e:
        print(e)
    print("\nTesting empty plant name..")
    try:
        print(check_plant_health(None, 4, 5))
    except ValueError as e:
        print(e)
    print("\nTesting bad water level...")
    try:
        print(check_plant_health("carrote", 15, 3))
    except ValueError as e:
        print(e)
    print("\nTesting bad sunlight hours...")
    try:
        print(check_plant_health("fern", 9, 0))
    except ValueError as e:
        print(e)
    print("\nAll error raising tests completed!")


test_plant_checks()
