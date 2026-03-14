class Plant:
    def __init__(self, name: str, starting_height: int, starting_age: int) -> None:
        self.name: str = name
        self.height: int = starting_height
        self.age: int = starting_age


if __name__ == "__main__":

    print("=== Plant Factory Output ===")

    plants: list[Plant] = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120)
    ]

    for i in range(5):
        p = plants[i]
        print(f"Created: {p.name} ({p.height}cm, {p.age} days)")

    print("\nTotal plants created: 5")