import stdio, random

RANGE = 1000000

Secret = random.randrange(1 ,RANGE + 1)

print("Guess a Number between 1 and %d" %RANGE)

Guess = 0
while Guess != Secret:
    print("What Is Your Guess?", end=' ')
    Guess = stdio.readint()
    if Guess > Secret: print("Too High!")
    elif Guess < Secret: print("Too Low")
    else : print("Excellent! \n You Win!")