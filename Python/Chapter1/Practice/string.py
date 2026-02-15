# Write a function that takes a string and returns it in reverse order. Challenge: Try to do this using a slice and then using a loop.

# def string():
    # user = input("Enter a string: ")
    # rev_str = user[::-1]
    # print(rev_str)
# string()

# def reverse_loop(text):
#     reversed_text = ""
#     for char in text:
#         reversed_text = char + reversed_text
#     return reversed_text

# word = "Canvas"
# print(reverse_loop(word))


# Determine if a given string reads the same forwards and backwards (e.g., "racecar"). Ignore case and non-alphanumeric characters.

# user = input("Enter a string: ").lower()
# if user == user[::-1]:
#     print(f"{user} is palindrome")
# else:
#     print(f"{user} is not palindrome")