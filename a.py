import turtle
import math
import random

screen = turtle.Screen()
screen.setup(1000, 650)
screen.bgcolor("black")
screen.title("I Love You in 20 Languages")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

words = [
    "our rasiq sir", "is not", "a tea'cher",
    "he is a dubbing", "le gend", "愛してる",
    "he explains ", "사랑해", "python so",
    "well that", "errors start",
    "feeling confident", "😁 😅",
    "luv u ", "Σ' rasiq",
    "one and only legend rasiq sir",
    "sir ", "我爱你", "keep blessing",
    "keep shinging"
]

colors = ["red", "tomato", "coral", "salmon",
          "orange", "hotpink", "lightcoral"]

def draw_heart(cx, cy, size):

    index = 0
    y = 1.15

    while y >= -1.15:

        x = -1.4

        while x <= 1.4:

            # Heart equation
            value = (x*x + y*y - 1)**3 - x*x*y**3

            if value <= 0:

                pen.penup()
                pen.goto(cx + x * size, cy + y * size)

                pen.color(random.choice(colors))

                pen.write(
                    words[index % len(words)],
                    align="center",
                    font=("Arial", 9, "bold")
                )

                index += 1

            x += 0.38

        y -= 0.16


# Draw two hearts
draw_heart(-180, 20, 115)
draw_heart(180, 20, 115)

turtle.done()