class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        if height < 0:
            print("Error, height can't be negative")
            height = 0
        if age < 0:
            print("Error, age can't be negative")
            age = 0
        self._name = name
        self._height = height
        self._age = age
        print(f"Plant created: {self._name.capitalize()}: "
              f"{self._height:.1f}cm, {self._age} days old")

    def show(self) -> None:
        print(f"Current state : {self._name.capitalize()}: "
              f"{self._height:.1f}cm, {self._age} days old")

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_name(self, name: str) -> None:
        self._name = name
        print(f"Name updated: {self._name}")

    def set_height(self, height: float) -> None:
        if height < 0:
            print("Error, height can't be negative")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print("Error, age can't be negative")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def grow(self, size: float) -> None:
        if size < 0:
            print("Error, size can't be negative")
        else:
            self._height += size

    def age(self, days: int) -> int:
        if days < 0:
            print("Error, days must be a positive integer")
        else:
            self._age += days
        return self._age


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("rose", 15, 10)
    print("")
    plant.set_height(25)
    if plant.get_height() != 25:
        print("Height update rejected")
    plant.set_age(30)
    if plant.get_age() != 30:
        print("Age update rejected")
    print("")
    plant.set_height(-5)
    if plant.get_height() != -5:
        print("Height update rejected")
    plant.set_age(-15)
    if plant.get_age() != -15:
        print("Age update rejected")
    print("")
    plant.show()
