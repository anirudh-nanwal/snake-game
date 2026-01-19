from turtle import Turtle
from typing import Tuple

from models.game_screen import GameScreen
import time
from constants import DIR_LEFT, DIR_DOWN, DIR_UP, DIR_RIGHT, TURN_ANGLE, MOVE_DISTANCE
from constants import SEGMENT_POSITIONS, SNAKE_SHAPE, SNAKE_COLOR
from constants import DELAY

class Snake(GameScreen):

    def __init__(self) -> None:
        super().__init__()
        self.__segments = []
        self.__curr_direction = DIR_RIGHT
        self.__listen_key_press()
        self.__init_snake()
        self.head = self.__segments[0]
        self.__move()

    def __listen_key_press(self):
        """Listener for key pressed
        Returns:
            None
        """
        super().on_key_press(self.move_up, DIR_UP)
        super().on_key_press(self.move_left, DIR_LEFT)
        super().on_key_press(self.move_down, DIR_DOWN)
        super().on_key_press(self.move_right, DIR_RIGHT)

    def __create_segment(self, segment_position: Tuple[float, float]) -> Turtle:
        """
        Creates a new segment for the snake body
        Args:
            segment_position: A location tuple for the segment (x, y)
        Returns:
            A new Turtle segment
        """
        segment = Turtle()
        segment.penup()
        segment.goto(segment_position)
        segment.color(SNAKE_COLOR)
        segment.shape(SNAKE_SHAPE)
        return segment

    def __init_snake(self) -> None:
        """Initializes the snake segments
        Returns:
            None
        """
        for segment_position in SEGMENT_POSITIONS:
            segment = self.__create_segment(segment_position)
            self.__segments.append(segment)

    def __move(self, move_direction: str = DIR_RIGHT) -> None:
        """Moves the snake in passed move_direction
        Args:
            move_direction: Up, Right, Left, Down directions
        Returns:
            None
        """
        while self.game_is_on:
            super().update()
            time.sleep(DELAY)
            for seg_num in range(len(SEGMENT_POSITIONS) - 1, 0, -1):
                new_x = self.__segments[seg_num - 1].xcor()
                new_y = self.__segments[seg_num - 1].ycor()
                self.__segments[seg_num].goto(new_x, new_y)
            self.head.forward(MOVE_DISTANCE)
            self.__curr_direction = move_direction
            has_hit = self.detect_food_collision(self.head, self.food)
            if has_hit:
                self.__increase_length()
            self.detect_wall_collision(self.head)
            self.detect_tail_collision(self.head, self.__segments)

    def move_right(self) -> None:
        """Changes the snake direction to right
        Returns:
            None
        """
        if self.__curr_direction == DIR_DOWN:
            self.head.left(TURN_ANGLE)
        elif self.__curr_direction == DIR_UP:
            self.head.right(TURN_ANGLE)
        else:
            return
        self.__move(DIR_RIGHT)

    def move_up(self) -> None:
        """Change the snake direction to up
        Returns:
            None
        """
        if self.__curr_direction == DIR_LEFT:
            self.head.right(TURN_ANGLE)
        elif self.__curr_direction == DIR_RIGHT:
            self.head.left(TURN_ANGLE)
        else:
            return
        self.__move(DIR_UP)

    def move_down(self) -> None:
        """Changes the snake direction to down
        Returns:
            None
        """
        if self.__curr_direction == DIR_RIGHT:
            self.head.right(TURN_ANGLE)
        elif self.__curr_direction == DIR_LEFT:
            self.head.left(TURN_ANGLE)
        else:
            return
        self.__move(DIR_DOWN)

    def move_left(self) -> None:
        """Changes the snake direction to left
        Returns:
            None
        """
        if self.__curr_direction == DIR_UP:
            self.head.left(TURN_ANGLE)
        elif self.__curr_direction == DIR_DOWN:
            self.head.right(TURN_ANGLE)
        else:
            return
        self.__move(DIR_LEFT)

    def __increase_length(self):
        new_x = self.__segments[-1].xcor()
        new_y = self.__segments[-1].ycor()
        new_segment = self.__create_segment((new_x, new_y))
        self.__segments.append(new_segment)
        SEGMENT_POSITIONS.append((new_x, new_y))