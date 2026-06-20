import turtle

print(type(dir(turtle.color())))
print(len(dir(turtle.color())))

for i in range(len(dir(turtle.color()))):
    print(dir(turtle)[i])
