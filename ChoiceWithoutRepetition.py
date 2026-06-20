import sys
import random

m = int(sys.argv[1]) # دریافت ورودی ها از کاربر
n = int(sys.argv[2])

perm = [i for i in range(n)] # تولید یک ارایه از صفر تا ان

for i in range(m):
    r = random.randrange(i, n)              # انتخاب یک عدد رندوم در بازه ای تا ان برای تکرار نبودن اغداد
    perm[r] ,perm[i] = perm[i] ,perm[r]     # سواپ کردن عدد رندوم انتخاب شده با یک از اندیس های اولیه برای نمایش دادن به کاربر

for i in range(m):
    print(str(perm[i]) , end=' ')           # چاپ مقادیر به صورت تک تک با جدا کننده فاصله

print()                                     # پرینت خالی جهات خواناتر شدن نتیجه هنگام چاپ 
