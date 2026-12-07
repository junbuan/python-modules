class Plant:
    def __init__(self, name: str, height: float, how_old: int, growth_rate:
                 float = 1.0) -> None:
        self.name = name
        self._height = height
        self.how_old = how_old
        self.growth_rate = growth_rate

    def age(self) -> None:
        self.how_old += 1

    def growth(self) -> None:
        self._height += self.growth_rate

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self.how_old} days old")


if __name__ == "__main__":
    plants: list[Plant] = [Plant("Rose", 25.0, 30, 0.8),
                           Plant("Oak", 200.0, 365, 0.2),
                           Plant("Cactus", 5.0, 90, 0.1),
                           Plant("Sunflower", 80.0, 45, 3.0),
                           Plant("Fern", 15.0, 120, 0.5)]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created:", end=" ")
        plant.show()
