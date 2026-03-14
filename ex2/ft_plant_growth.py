class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name: str = name
        self.height: int = height
        self.age: int = age

    def grow(self, cm: int) -> None:
        """Increase the plant's height by cm."""
        self.height += cm

    def age_one_day(self) -> None:
        """Increase the plant's age by one day."""
        self.age += 1

    def get_info(self) -> None:
        """Print the current info about the plant."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        
        
if __name__ == "__main__":
    plants = [
    Plant("Rose", 25, 30),
    Plant("Sunflower", 80, 45),
    Plant("Cactus", 15, 120)
    ]

    growth_per_day = [1, 2, 0]  # each plant grows differently per day

    print("=== Day 1 ===")
    for p in plants:
        p.get_info()

    for day in range(7):
        for i in range(len(plants)):
            plants[i].grow(growth_per_day[i])
            plants[i].age_one_day()

    print("=== Day 7 ===")
    for p in plants:
        p.get_info()

    print("Growth this week:")
    for i in range(len(plants)):
        print(f"{plants[i].name}: +{growth_per_day[i]*7}cm")
        
        
        
# if __name__ == "__main__":

#     rose = Plant("Rose", 25, 30)
    
#     print("=== Day 1 ===")
#     rose.get_info()

#     simulate 7 days
#     growth_per_day = 1  # cm per day
#     for day in range(7):
#         rose.grow(growth_per_day)
#         rose.age_one_day()

#     print("=== Day 7 ===")
#     rose.get_info()
#     print(f"Growth this week: +{growth_per_day*7}cm")