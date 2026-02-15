# Problem: Given a string, find the first non-repeated character.

input_str = "fhguhrjtoierufthrntghz"

for char in input_str:
    print(char)
    if input_str.count(char) == 1:
        print("The char is", char)
        break