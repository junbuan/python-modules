def input_temperature(temperature: str) -> int:
    temp = int(temperature)          # raises ValueError itself for "abc"
    if temp < 0 or temp > 40:        # or: if not 0 <= temp <= 40
        raise ValueError(f"{temp}°C is not a valid temperature for plants (0-40)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    tests = ["25", "abc"]
    for test in tests:
        print(f"\nInput data is '{test}'")
        try:
            temp = input_temperature(test)
            print(f"Temperature is now {temp}")
        except ValueError as e:
            # Exception
            print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
