weather = "Snowy"

if weather == "Sunny":
    Activity = "Go for walk"
elif weather == "Rainy":
    Activity = "Read a book"
elif weather == "Snowy":
    Activity = "Make a Snowman"
else:
    Activity = "not defined yet"

print(f"The weather, outside is: {weather}\n{Activity}")