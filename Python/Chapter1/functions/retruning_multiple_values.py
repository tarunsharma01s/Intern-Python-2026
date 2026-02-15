# Problem: Create a function that returns both the area and circumference of a circle given its radius.

# area = pi*r*r 
# cirumference = 2*pi*r


def circle(r):
    area = 3.14*r*r
    cirumference = 2*3.14*r
    return area,cirumference

a, c = circle(7)
print("area:",a,"cirumference:",c)