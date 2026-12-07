class Plant:
    def __init__(self, name: str, height: float, how_old: int, growth_rate:
                 float = 1.0) -> None:
        self._name = name
        self._height = height
        self._how_old = how_old
        self._growth_rate = growth_rate

    def age(self) -> None:
        self._how_old += 1

    def growth(self) -> None:
        self._height += self._growth_rate

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._how_old

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = value
            print(f"Height update: {value}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age cant be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._how_old} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    print("Current state:", end=" ")
    rose.show()
