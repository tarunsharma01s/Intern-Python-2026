# Problem: Reverse a string using a loop.
string = "Tarun Sharma"
rev_string = ""

for i in string:
    rev_string = i + rev_string
    # rev_string += i
print(rev_string)