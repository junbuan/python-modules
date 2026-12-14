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
            self._how_old = age
            print(f"Age updated: {age} days")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._how_old} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, how_old: int, color: str,
                 growth_rate: float = 1.0) -> None:
        super().__init__(name, height, how_old, growth_rate)
        self.color = color
        self.bloomed = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self._name} is blooming beautifully")

        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, how_old: int, trunk_diameter:
                 float, growth_rate: float = 1.0) -> None:
        super().__init__(name, height, how_old, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, how_old: int, harvest_season:
                 str, growth_rate: float = 1.0) -> None:
        super().__init__(name, height, how_old, growth_rate)
        self.harvest_season = harvest_season
        self.nutrional_value = 0

    def growth(self) -> None:
        super().growth()
        self.nutrional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutrional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April", 2.1)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for tomat in range(1, 21):
        tomato.growth()
        tomato.age()
    tomato.show()
