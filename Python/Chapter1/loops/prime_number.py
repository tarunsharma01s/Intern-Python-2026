
num = 6
isprime = True
if num > 1:
    for i in range(2,num):
        if (num % i) == 0:
            isprime = False
            break
print(isprime)