import turtle as tr
from random import random as rd

for i in range(100):
    tr.color(rd(),rd(),rd())
    tr.fd(int(rd()*100))
    tr.right(int(rd()*360))
tr.done()