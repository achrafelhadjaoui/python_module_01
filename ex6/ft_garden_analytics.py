#!/usr/bin/env python3

class Plant:
    """
    Represents a plant with basic attributes and analytics.
    """ 
    def __init__(self, name: str, height: int) -> None:
        self.name: str = name
        self.height: int = height
        
    def growth(self, days: int) -> None:
        """
        Simulate plant growth over a number of days.
        """
        growth_rate: int = 2  # cm per day
        self.height += growth_rate * days
        print(f"{self.name} grew to {self.height}cm after {days} days.")
        
class FloweringPlant(Plant):
    """
    Represents a flowering plant with bloom analytics.
    """
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color: str = color
        
    def bloom(self) -> None:
        print(f"The {self.color} {self.name} has bloomed!")
        
class PrizeFlower(FloweringPlant):
    """
    Represents a prize-winning flower with special analytics.
    """
    def __init__(self, name: str, height: int, color: str, prize_points: int) -> None:
        super().__init__(name, height, color)
        self.prize_points: int = prize_points
        
class Garden:
    """_summary_
    """
    count: int = 0
    def __init__(self, name: str, plants: list[Plant] = None, ) -> None:
        self.name: str = name
        self.plants: list[Plant] = []
        Garden.count += 1
        
    
        