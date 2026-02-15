# Problem: Write a function that takes variable number of arguments and returns their sum.

def add(*args):
    print(args)
    # for i in args:
    #     print(i*2)
    return sum(args)
# add(45,45,10)
print(add(34,54,2))