
while True:
    user = int(input("Enter a number: "))
    if user in range(1,11):
        print("You Entered", user)
        break
    else:
        print("Invalid number, please try again later.")