from random import randint
from typing import Tuple



class Utils:

    @staticmethod
    def location(min_x: int, max_x: int, min_y: int, max_y: int) -> Tuple[int, int]:
        """
        Generates a random location tuple on screen
        Args:
            min_x: Minimum X coordinate
            max_x: Maximum X coordinate
            min_y: Minimum Y coordinate
            max_y: Maximum Y coordinate
        Returns:
            New random location tuple (x -> int, y -> int)
        """
        return randint(min_x, max_x), randint(min_y, max_y)