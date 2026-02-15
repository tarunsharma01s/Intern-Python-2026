# Problem: Calculate the sum of even numbers up to a given number n.

num = 102
count = 0

for i in range(1,num+1):
    if i % 2 == 0:
        count += i

print("The sum of even numbers is:", count)