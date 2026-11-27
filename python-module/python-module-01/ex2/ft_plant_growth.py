class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, "
              f"{self._age} days old")

    def grow(self, size: float = 0.8) -> None:
        self.height += size

    def age(self, days: int = 1) -> int:
        self._age += days
        return self._age


if __name__ == "__main__":
    start_size = 25
    rose = Plant("Rose", start_size, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {i} ===")
        rose.show()
    print(f"Growth this week: {rose.height - start_size:.1f}cm")
