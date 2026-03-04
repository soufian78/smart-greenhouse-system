def water_plants(plant_list):
    """Water each plant in the list and raise an error
     if a plant is invalid."""
    print("Opening watering system")
    try:
        caught = False
        for p in plant_list:
            if not type(p) is str or p == "":
                caught = True
                raise ValueError("Error: Cannot water None - invalid plant!")
            print(f"Watering {p}")
    except ValueError as e:
        print(f"{e}")
    finally:
        print("Closing watering system (cleanup)")
    if caught is False:
        print("Watering completed successfully!")


def test_watering_system():
    """Test the watering system with valid and invalid plant lists."""
    print("=== Garden Watering System ===")
    print()
    print("Testing normal watering...")

    plants = ["tomato", "lettuce", "carrots"]
    water_plants(plants)
    print()
    print("Testing with error...")
    plants2 = ["tomato", 2]
    water_plants(plants2)
    print()
    print("Cleanup always happens, even with errors!")


test_watering_system()
