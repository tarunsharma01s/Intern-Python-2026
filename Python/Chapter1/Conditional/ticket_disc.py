age = int(input("Enter your age: "))
day = "Wednesday"

price = 12 if age >= 12 else 8

if day == "Wednesday":
    price -= 2

print(f"Ticket price for you: ${price}")
