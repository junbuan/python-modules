class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 1.0) -> None:
        self.name = name
        self.height = height
        self.days_old = age
        self.growth_rate = growth_rate
    
    def growth(self) -> None:
        self.height += self.growth_rate

    def age(self, days: int = 1) -> None:
        self.days_old += days

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")

if __name__ == "__main__":
    rose = Plant("Rose", 25, 30, growth_rate=0.8)
    start_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(1, 8):
        print(f"== Day {day} ==")
        rose.growth()
        rose.age()
        rose.show()
print(f"Growth this week: {round(rose.height - start_height, 1)}cm")
