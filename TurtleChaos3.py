import stddraw 
from random import random as rd

x ,y = 0, 0
n = 1000


for i in range(n):
    pb = rd()
    if pb < 0.4:
        x =  0.31*x - 0.53*y + 0.89
        y = -0.46*x - 0.29*y + 1.04
    elif 0.4 <= pb < 0.55:
        x = 0.31*x - 0.08*y + 0.22
        y = 0.15*x - 0.45*y + 0.34
    else :
        x = 0.55*y + 0.01
        y = 0.69*x - 0.2*y + 0.38
    stddraw.point(x*10, y*10, "black")
    stddraw.show()

