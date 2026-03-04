def garden_operations():
    """Show how common Python errors are raised and caught."""
    try:
        print("Testing ValueError...")
        int('abc')
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print()
    try:
        print("Testing ZeroDivisionError...")
        int(10/0)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print()
    try:
        t = "file.txt"
        print("Testing FileNotFoundError...")
        open(t)
    except FileNotFoundError:
        print(f"Caught FileNotFoundError: No such file '{t}'")
        print()
    try:
        print("Testing KeyError...")
        lst = {"flower": 5, "rose": 2}
        print(lst["fern"])
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'")
        print()


def test_error_types():
    """Run all error tests and show the program keeps running."""
    print("=== Garden Error Types Demo ===")
    print()
    garden_operations()
    print("Testing multiple errors together...")
    caught = False
    try:
        int("200")
    except ValueError:
        print("Caught an error, but program continues!")
        caught = True
    try:
        10/0
    except ZeroDivisionError:
        if caught is False:
            print("Caught an error, but program continues!")
    print()
    print("All error types tested successfully!")


test_error_types()
