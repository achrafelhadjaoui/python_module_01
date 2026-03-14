#!/usr/bin/env python3

class Plant:
    """
    Represents a generic plant with basic attributes.
    """

    def __init__(self, name: str, height: int, age: int) -> None:
        """
        Initialize a plant with name, height (cm), and age (days).
        """
        self.name: str = name
        self.height: int = height
        self.age: int = age


class Flower(Plant):
    """
    Represents a flower plant with a color.
    """

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        """
        Initialize a flower with plant attributes and color.
        """
        super().__init__(name, height, age)
        self.color: str = color

    def bloom(self) -> None:
        """
        Simulate the flower blooming.
        """
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """
    Represents a tree with a trunk diameter.
    """

    def __init__(self, name: str, height: int, age: int, trunk_diameter: int) -> None:
        """
        Initialize a tree with plant attributes and trunk diameter.
        """
        super().__init__(name, height, age)
        self.trunk_diameter: int = trunk_diameter

    def produce_shade(self) -> None:
        """
        Simulate the tree providing shade.
        """
        print(f"{self.name} provides 78 square meters of shade")


class Vegetable(Plant):
    """
    Represents a vegetable plant with harvest season and nutritional value.
    """

    def __init__(
        self,
        name: str,
        height: int,
        age: int,
        harvest_season: str,
        nutritional_value: str
    ) -> None:
        """
        Initialize a vegetable with plant attributes and nutrition info.
        """
        super().__init__(name, height, age)
        self.harvest_season: str = harvest_season
        self.nutritional_value: str = nutritional_value

    def describe_nutrition(self) -> None:
        """
        Describe the vegetable's nutritional value.
        """
        print(f"{self.name} is rich in {self.nutritional_value}")


if __name__ == "__main__":
    """
    Entry point of the program. Creates and displays plant types.
    """

    print("=== Garden Plant Types ===\n")

    flower1: Flower = Flower("Rose", 25, 30, "red")
    flower2: Flower = Flower("Tulip", 20, 25, "yellow")

    tree1: Tree = Tree("Oak", 500, 1825, 50)
    tree2: Tree = Tree("Pine", 450, 1500, 40)

    veg1: Vegetable = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
    veg2: Vegetable = Vegetable("Carrot", 30, 70, "autumn", "vitamin A")

    print(f"\n{flower1.name} (Flower): {flower1.height}cm, {flower1.age} days, {flower1.color} color")
    flower1.bloom()

    print(f"\n{tree1.name} (Tree): {tree1.height}cm, {tree1.age} days, {tree1.trunk_diameter}cm diameter")
    tree1.produce_shade()

    print(f"\n{veg1.name} (Vegetable): {veg1.height}cm, {veg1.age} days, {veg1.harvest_season} harvest")
    veg1.describe_nutrition()