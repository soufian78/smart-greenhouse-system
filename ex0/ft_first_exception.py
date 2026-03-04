def check_temperature(temp_str):
    """
    Validate and convert a temperature string.

    Parameters:
        temp_str (str): Temperature value provided as a string.
    Behavior:
        Prints an error message when:
        - The input is not a valid number.
        - The temperature is greater than 40°C.
        - The temperature is less than 0°C.
    """
    try:
        tmp = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return
    if tmp > 40:
        print(f"Error: {tmp}°C is too hot for plants (max 40°C)")
        return
    elif tmp < 0:
        print(f"Error: {tmp}°C is too cold for plants (min 0°C)")
        return
    return tmp


def test_temperature_input():
    temperatures = ["25", "abc", "100", "-50"]
    print("=== Garden Temperature Checker ===")
    print()
    for t in temperatures:
        print(f"Testing temperature: {t}")
        tmp = check_temperature(t)
        if tmp is not None:
            print(f"Temperature {tmp}°C is perfect for plants!")
        print()
    print("All tests completed - program didn't crash!")


test_temperature_input()
