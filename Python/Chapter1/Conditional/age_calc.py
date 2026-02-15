age = int(input("Enter your age: "))
if age < 13:
    print("You are a Child")
elif age <= 19:
    print("You are Teenager")
elif age <= 59:
    print("You are an Adult")
else: 
    print("You are a Senior")