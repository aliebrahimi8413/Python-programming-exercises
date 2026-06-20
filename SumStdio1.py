import sys
import stdio

n = int(sys.argv[1])

total = 0
for i in range(n):
    total += stdio.readint()

print('Sum is %s' %total) # درصد اس در اینجا با درصد اس در زبان سی فرق می کند در اینجا پایتون خودش انتیجر را به استرینگ تبدیل می کند
                          #        است     print('Sum is ' + str(total))           که معادل 