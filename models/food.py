from turtle import Turtle

from constants import FOOD_COLOR, FOOD_SHAPE, FOOD_STRETCH_LEN, FOOD_STRETCH_WID, FOOD_POSITION_SPEED
from constants import FOOD_MIN_X, FOOD_MAX_X, FOOD_MIN_Y, FOOD_MAX_Y
from utils import Utils


class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape(FOOD_SHAPE)
        self.color(FOOD_COLOR)
        self.shapesize(stretch_len = FOOD_STRETCH_LEN, stretch_wid = FOOD_STRETCH_WID)
        self.speed(FOOD_POSITION_SPEED)
        self.penup()
        self.goto(Utils.location(FOOD_MIN_X, FOOD_MAX_X, FOOD_MIN_Y, FOOD_MAX_Y))

    def change_location(self) -> None:
        """
        Changes the location of the food
        :return: None
        """
        self.goto(Utils.location(FOOD_MIN_X, FOOD_MAX_X, FOOD_MIN_Y, FOOD_MAX_Y))
