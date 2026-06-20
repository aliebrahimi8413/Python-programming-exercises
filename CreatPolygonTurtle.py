import turtle
from random import random as rd
import sys

n = int(sys.argv[1])
turtle.color((rd(), rd(), rd()))

for _ in range(n):
    turtle.forward(100)
    turtle.left(angle=360/n)

turtle.done()