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
        self._stat = self.Stat(self)

    def show(self) -> None:
        self._stat._tot_show += 1
        print(f"{self._name.capitalize()}: {self._height:.1f}cm, "
              f"{self._age} days old")

    def get_stat(self) -> "Plant.Stat":
        return self._stat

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
        self._stat._tot_growth += 1
        if size < 0:
            print("Error, size can't be negative")
        else:
            self._height += size

    def age(self, days: int) -> int:
        self._stat._tot_age += 1
        if days < 0:
            print("Error, days must be a positive integer")
        else:
            self._age += days
        return self._age

    @staticmethod
    def is_more_than_a_year(days: int) -> bool:
        return days > 365

    @classmethod
    def anonymous(cls, height: float = 0, age: int = 0) -> "Plant":
        return cls("Unknown", height, age)

    class Stat:
        def __init__(self, plant: "Plant") -> None:
            self._tot_growth = 0
            self._tot_age = 0
            self._tot_show = 0
            self.plant = plant

        def show_totals(self) -> None:
            print(f"Stats: {self._tot_growth} grow, "
                  f"{self._tot_age} age, {self._tot_show} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._isblooming = False

    def bloom(self) -> None:
        if self._isblooming:
            print(f"{self._name.capitalize()} has already bloomed")
        else:
            self._isblooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._isblooming:
            print(f" {self._name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self._name.capitalize()} has not bloomed yet")


class Tree(Plant):
    class Stat(Plant.Stat):
        def __init__(self, tree: "Tree") -> None:
            super().__init__(tree)
            self._tot_shade = 0

        def show_totals(self) -> None:
            super().show_totals()
            print(f" {self._tot_shade} shade")

    _stat: Stat

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._stat._tot_shade += 1
        print(f"Tree {self._name.capitalize()} now produces a shade of "
              f"{self._height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season.capitalize()}")
        print(f" Nutritional value: {self.nutritional_value}")

    def age(self, days: int) -> int:
        new_age = super().age(days)
        self.nutritional_value += days
        return new_age


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, nb_seeds: int) -> None:
        super().__init__(name, height, age, color)
        self.nb_seeds = nb_seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.nb_seeds}")

    def bloom(self, seeds: int = 0) -> None:
        super().bloom()
        self.nb_seeds += seeds


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name().capitalize()}]")
    plant.get_stat().show_totals()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_more_than_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_more_than_a_year(400)}")
    print("\n=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print("")
    print("=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("sunflower", 80, 45, "yellow", 0)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom(42)
    sunflower.show()
    display_stats(sunflower)
