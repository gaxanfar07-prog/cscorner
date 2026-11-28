import turtle

t = turtle.Turtle()
turtle.bgcolor("black")

t.color("red")
t.pensize(3)
t.speed(2)

t.begin_fill()
t.fillcolor("red")

t.left(140)
t.forward(180)
t.circle(-90, 200)
t.left(120)
t.circle(-90, 200)
t.forward(180)
t.end_fill()

turtle.done()

# import turtle
# import math


# # heart.color("red")
# # heart.penup()

# # Name# screen = turtle.Screen()
# screen.bgcolor("pink")
# screen.title("gazanfar❤️")
# screen.setup(800, 600)
# screen.tracer(0)

# # Heart
# heart = turtle.Turtle()
# heart.hideturtle()
# heart.speed(0)
# name = turtle.Turtle()
# name.hideturtle()
# name.penup()
# name.color("white")

# # Heart animation
# scale = 12

# def draw_heart(size):
#     heart.clear()
#     heart.penup()
#     heart.goto(0, -100)
#     heart.pendown()
#     heart.begin_fill()

#     for i in range(361):
#         angle = math.radians(i)
#         x = 16 * math.sin(angle)**3
#         y = (13 * math.cos(angle)
#              - 5 * math.cos(2*angle)
#              - 2 * math.cos(3*angle)
#              - math.cos(4*angle))

#         heart.goto(x * size, y * size)

#     heart.end_fill()

# def animate():
#     global scale

#     draw_heart(scale)

#     name.clear()
#     name.goto(0, -230)
#     name.write("gazanfar",
#                align="center",
#                font=("Arial", 30, "bold"))

#     screen.update()

#     scale += 0.15
#     if scale > 13:
#         scale = 11

#     screen.ontimer(animate, 50)

# animate()
# turtle.done()

# import numpy as np
# import matplotlib.pyplot as plt
# import random
# import math

# random.seed(10)
# np.random.seed(10)

# fig, ax = plt.subplots(figsize=(9, 12))
# fig.patch.set_facecolor("#05000e")
# ax.set_facecolor("#05000e")

# ax.set_xlim(-6, 6)
# ax.set_ylim(-2, 11)
# ax.axis("off")

# # Starry background
# for i in range(180):
#     x = random.uniform(-6, 6)
#     y = random.uniform(-2, 11)
#     ax.scatter(x, y, s=random.uniform(1, 5),
#                color="white", alpha=random.uniform(.2, .8))

# # Ground energy rings
# for r, color in zip(
#     [4.7, 3.8, 2.9, 2.0],
#     ["#8b673e", "#789c4c", "#4b9b6a", "#388c91"]
# ):
#     t = np.linspace(0, 2*np.pi, 300)
#     ax.plot(r*np.cos(t), 0.65 + r*0.13*np.sin(t),
#             color=color, linewidth=1.3, alpha=.6)

# # Recursive tree branches
# tips = []

# def branch(x, y, angle, length, width, depth):
#     if depth == 0:
#         tips.append((x, y))
#         return

#     x2 = x + length * np.cos(angle)
#     y2 = y + length * np.sin(angle)

#     # Branch color gradient
#     color = "#b8c92b" if depth > 3 else "#45d84b"

#     ax.plot([x, x2], [y, y2],
#             color=color, linewidth=width,
#             solid_capstyle="round")

#     spread = random.uniform(0.25, 0.48)

#     branch(x2, y2, angle + spread,
#            length * random.uniform(.72, .84),
#            width * .72, depth-1)

#     branch(x2, y2, angle - spread,
#            length * random.uniform(.72, .84),
#            width * .72, depth-1)

# # Main trunk
# ax.plot([0, 0], [-0.1, 2.8],
#         color="#e77823", linewidth=10,
#         solid_capstyle="round")

# # Main tree structure
# branch(0, 2.8, np.pi/2, 2.4, 6, 5)
# branch(0, 2.8, np.pi/2 + .65, 2.4, 5, 5)
# branch(0, 2.8, np.pi/2 - .65, 2.4, 5, 5)

# # Roots
# for i in range(22):
#     angle = random.uniform(0, 2*np.pi)
#     length = random.uniform(.5, 1.7)

#     x2 = length * np.cos(angle)
#     y2 = -0.1 + length * np.sin(angle) * .6

#     ax.plot([0, x2], [-0.1, y2],
#             color=random.choice(["#b6a52a", "#8a9d26", "#9a7c27"]),
#             linewidth=random.uniform(.5, 1.5),
#             alpha=.8)

# # Flower drawing
# flower_colors = [
#     "#ff73bb", "#ff91cb", "#ffb2d9",
#     "#74e6ed", "#9beaff", "#ff9b9b"
# ]

# def flower(x, y, size):
#     color = random.choice(flower_colors)

#     # Five petals
#     for i in range(5):
#         angle = 2*np.pi*i/5
#         px = x + size*.65*np.cos(angle)
#         py = y + size*.65*np.sin(angle)

#         ax.scatter(px, py,
#                    s=size*85,
#                    color=color, alpha=.9)

#     # Flower center
#     ax.scatter(x, y, s=size*55,
#                color="#ffe2a0", zorder=5)

# # Blossoms across the canopy
# for x, y in tips:
#     for j in range(random.randint(2, 4)):
#         fx = x + random.uniform(-.35, .35)
#         fy = y + random.uniform(-.25, .25)
#         flower(fx, fy, random.uniform(.07, .13))

# #  Additional flowers to fill canopy
# for i in range(180):
#     x = random.uniform(-3.6, 3.6)
#     y = random.uniform(5.1, 7.9)

#     # Rounded canopy boundary
#     if ((x/3.8)**2 + ((y-6.5)/1.8)**2) < 1:
#         flower(x, y, random.uniform(.06, .11))

# # Final appearance
# ax.set_aspect("equal")
# plt.tight_layout()
# plt.savefig("glowing_tree.png",
#             dpi=200,
#             facecolor=fig.get_facecolor(),
#             bbox_inches="tight")

# plt.show()