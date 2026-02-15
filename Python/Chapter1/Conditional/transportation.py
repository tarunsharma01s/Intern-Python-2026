"""
<3 km : Walk
3-15 km : Bike
>15 km : Car
"""

distance = 2
if distance < 3:
    option = "Walk"
elif distance <= 15:
    option = "Bike"
else:
    option = "Car"

print("You should choose:", option)