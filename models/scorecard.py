from turtle import Turtle
from constants import FONT_COLOR, FONT_FAMILY, FONT_SIZE, FONT_TYPE, FONT_ALIGN_CENTER, CENTER_SCREEN
from constants import SCORE_CARD_X, SCORE_CARD_Y

class ScoreCard(Turtle):

    def __init__(self) -> None:
        super().__init__()
        self.color(FONT_COLOR)
        self.hideturtle()
        self.penup()
        self.goto(SCORE_CARD_X, SCORE_CARD_Y)
        self.score = 0
        self.__update_score_card()

    def increase_score(self) -> None:
        """
        Increases the score when snake eats the food
        :return: None
        """
        self.score += 1
        self.__update_score_card()

    def __update_score_card(self) -> None:
        """
        Updates the score-card
        :return: None
        """
        self.clear()
        self.write(arg=f"Score: {self.score}", move=False, align=FONT_ALIGN_CENTER, font=(FONT_FAMILY, FONT_SIZE, FONT_TYPE))

    def show_final_score(self) -> None:
        """
        Show final score once game over
        :return: None
        """
        self.goto(CENTER_SCREEN)
        self.write(arg="Game Over", move=False, align=FONT_ALIGN_CENTER, font=(FONT_FAMILY, FONT_SIZE, FONT_TYPE))