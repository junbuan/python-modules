class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, "
                  f"{self._show} show")

    def __init__(self, name: str, height: float, how_old: int, growth_rate:
                 float = 1.0) -> None:
        self._name = name
        self._height = height
        self._how_old = how_old
        self._growth_rate = growth_rate
        self._stats = Plant._Stats()

    def age(self, days: int = 1) -> None:
        self._how_old += days
        self._stats.add_age()

    def growth(self) -> None:
        self._height += self._growth_rate
        self._stats.add_grow()

    def get_name(self) -> str:
        return self._name

    def get_stats(self) -> _Stats:
        return self._stats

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
        self._stats.add_show()

    @staticmethod
    def is_older(value: int) -> str:
        if value > 365:
            return ("True")
        else:
            return ("False")

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, color, growth_rate)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    class _Stats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade} shade")

    def __init__(self, name: str, height: float, how_old: int, trunk_diameter:
                 float, growth_rate: float = 1.0) -> None:
        super().__init__(name, height, how_old, growth_rate)
        self.trunk_diameter = trunk_diameter
        self._tree_stats = Tree._Stats()
        self._stats = self._tree_stats

    def produce_shade(self) -> None:
        self._tree_stats.add_shade()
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


def show_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.get_stats().display()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print("Is 30 days more than a year? -> "
          f"{Plant.is_older(30)}")
    print("Is 400 days more than a year? -> "
          f"{Plant.is_older(400)}")

    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", growth_rate=8.0)
    rose.show()
    show_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.growth()
    rose.bloom()
    rose.show()
    show_stats(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    show_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", growth_rate=30.0)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.growth()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    show_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    show_stats(unknown)
