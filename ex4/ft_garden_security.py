#!/usr/bin/env python3

class SecurePlant:
    """
    A secure plant class that protects its data from invalid values.
    """

    def __init__(self, name: str) -> None:
        self._name: str = name
        self._height: int = 0
        self._age: int = 0

    def set_height(self, new_height: int) -> None:
        if new_height < 0:
            print(f"Invalid operation attempted: height {new_height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self._height = new_height
            print(f"Height updated: {self._height}cm [OK]")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"Invalid operation attempted: age {new_age} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days [OK]")

    def get_height(self) -> int:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_name(self) -> str:
        return self._name


if __name__ == "__main__":
    print("=== Garden Security System ===")

    plant = SecurePlant("Rose")
    print(f"Plant created: {plant.get_name()}")

    plant.set_height(25)
    plant.set_age(30)

    plant.set_height(-5)

    print(
        f"Current plant: {plant.get_name()} "
        f"({plant.get_height()}cm, {plant.get_age()} days)"
    )