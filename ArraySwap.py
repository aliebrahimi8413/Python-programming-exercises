a = [5 ,2 ,4 ,9 ,29 ,48 ,9 ,11]

n = len(a)
for i in range(n//2):
    temp = a[i]
    a[i] = a[n - i - 1]
    a[n - i - 1] = temp
print(a)