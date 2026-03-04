
class GardenError(Exception):
    """Base class for all garden-related errors."""
    pass


class PlantError(GardenError):
    """Raised when a plant has invalid data."""
    pass


class WaterError(GardenError):
    """Raised when there is not enough water in the tank."""
    pass


class Plant:
    """Store basic information about a plant."""
    def __init__(self, name, height, water_level, sunlight_hours):
        self.name = name
        self.height = height
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours


class GardenManager:
    """Manage a garden, its plants, and watering system."""
    def __init__(self, tank):
        self.tank = tank
        self.garden = []

    def add_plant(self, plant):
        """Add a plant to the garden or raise an
         error if the name is invalid."""
        try:
            if plant.name is None:
                raise PlantError("Error adding plant: "
                                 "Plant name cannot be empty!")
            self.garden.append(plant)
            print(f"Added {plant.name} successfully")
        except PlantError as e:
            print(e)

    def water_plants(self, mount):
        """Water all plants and handle tank-related errors."""
        try:
            print("Opening watering system")
            for p in self.garden:
                if mount > self.tank:
                    raise WaterError("Caught GardenError:"
                                     " Not enough water in tank")
                p.height += 2
                self.tank -= mount
                print(f"Watering {p.name} - success")
        except WaterError as e:
            print(e)
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant_health(self, plant_name, water_level, sunlight_hours):
        """Check if a plant’s water and sunlight
          values are within valid limits."""
        try:
            if not plant_name:
                raise ValueError("Error: Plant name cannot be empty!")
            elif water_level > 10:
                raise ValueError(f"Error checking {plant_name}: "
                                 f"Water level {water_level} "
                                 "is too high (max 10)")
            elif water_level < 0:
                raise ValueError(f"Error checking {plant_name}: "
                                 f"Water level {water_level} "
                                 "is too low (min 0)")
            elif sunlight_hours > 12:
                raise ValueError(f"Error checking {plant_name}: "
                                 f"Sunlight hours {sunlight_hours} "
                                 "is too high (max 12)")
            elif sunlight_hours < 2:
                raise ValueError(f"Error checking {plant_name}: "
                                 f"Sunlight hours {sunlight_hours} "
                                 "is too low (min 2)")
            print(f"{plant_name}: healthy (water: {water_level}, "
                  f"sun: {sunlight_hours})")
        except ValueError as e:
            print(e)

    def watering_tank(self, mount):
        """Try to water plants from the tank and recover from tank errors."""
        try:
            for g in self.garden:
                if self.tank < mount:
                    raise GardenError("Caught GardenError: "
                                      "Not enough water in tank")
                g.height += 2
                self.tank -= mount
        except GardenError as e:
            print(e)
        print("System recovered and continuing...")


g = GardenManager(34)
plants = [Plant("tomato", 10, 5, 8),
          Plant("lettuce", 3, 15, 7),
          Plant(None, 3, 6, 8)]
print("=== Garden Management System ===")
print()
print("Adding plants to garden...")
for p in plants:
    g.add_plant(p)

print("\nWatering plants...")
g.water_plants(5)
print("Checking plant health...")
for p in g.garden:
    g.check_plant_health(p.name, p.water_level, p.sunlight_hours)
print("\nTesting error recovery...")
g.watering_tank(10)
print("\nGarden management system test complete!")
