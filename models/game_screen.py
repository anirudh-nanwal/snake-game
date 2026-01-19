from turtle import Screen, Turtle
from typing import Callable
from constants import SCREEN_TITLE, SCREEN_HEIGHT, SCREEN_WIDTH, SCREEN_BG_COLOR, SCREEN_TRACER, WALL_LIMIT
from models.food import Food
from models.scorecard import ScoreCard


class GameScreen:

    def __init__(self) -> None:
        self.food = Food()
        self.score_card = ScoreCard()
        self.__screen = Screen()
        self.__screen.title(SCREEN_TITLE)
        self.__screen.tracer(SCREEN_TRACER)
        self.__screen.bgcolor(SCREEN_BG_COLOR)
        self.__screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.__screen.listen()
        self.game_is_on = True

    def update(self) -> None:
        """Updates the screen
        Args:
            self
        Returns:
            None
        """
        self.__screen.update()

    def on_key_press(self, move_direction: Callable[[], object], key: str) -> None:
        """Callback function for key listener
        Args:
            move_direction: direction callback function
            key: direction to move
        Returns:
            None
        """
        self.__screen.onkey(move_direction, key)

    def detect_food_collision(self, snake_head: Turtle, food: Food) -> bool:
        """
        Detects if snake has hit the food or not
        :param snake_head: Head segment of the snake
        :param food: Food segment
        :return: True if snake has hit the food, else False
        """
        if snake_head.distance(food) < 15:
            self.score_card.increase_score()
            self.food.change_location()
            return True
        return False

    def detect_wall_collision(self, snake_head: Turtle) -> None:
        """
        Detects if snake has hit the wall
        :param snake_head: head of the snake
        :return: None
        """
        if (snake_head.xcor() > WALL_LIMIT or snake_head.xcor() < -WALL_LIMIT
                or snake_head.ycor() > WALL_LIMIT or snake_head.ycor() < -WALL_LIMIT):
            self.game_is_on = False
            self.score_card.show_final_score()
            self.__screen.exitonclick()

    def detect_tail_collision(self, snake_head: Turtle, segments: list[Turtle]) -> None:
        """
        Checks if snake has hit the tail
        Args:
            snake_head: Head of the snake
            segments: All the segments of the snake
        :return: None
        """
        for segment in segments[1:]:
            if snake_head.distance(segment) <= 0:
                self.game_is_on = False
                self.score_card.show_final_score()
                self.__screen.exitonclick()
