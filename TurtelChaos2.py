import turtle as tr 
from random import random as rd

n = 1000

x ,y = 0 ,0
tr.penup()
for i in range(n):
    r = rd()
    if r <= 0.02:
        x = 0.5
        y = 0.27*y
    elif 0.02 < r <= 0.17:
        x = -0.14*x + 0.26*y + 0.57
        y = 0.25*x + 0.22*y - 0.04
    elif 0.17 < r <= 0.3:
        x = 0.17*x - 0.21*y + 0.41
        y = 0.22*x + 0.18*y + 0.09
    else :
        x = 0.78*x + 0.03*y + 0.11
        y = -0.03*x + 0.74*y + 0.27
    tr.goto(x*300, y*300)
    tr.dot(3, "green")
tr.done()