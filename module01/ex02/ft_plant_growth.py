class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 1.0) -> None:
        self.name = name
        self.height = height
        self.how_old = age
        self.growth_rate = growth_rate

    def growth(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.how_old += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.how_old} days old")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30, 0.8)
    starting_height = rose.height
    rose.show()
    for day in range(1, 8):
        print(f"== Day {day} ==")
        rose.age()
        rose.growth()
        rose.show()
    print(f"Growth this week: {round(rose.height - starting_height, 1)}cm")
