'''
Assign a letter:
A(90-100)
B(80-89)
C(70-79)
D(60-69)
F(below 60)
'''

score = int(input("Enter Your grade: "))
if 90 <= score <= 100:
    print("'A' Grade")
elif 80 <= score <= 89:
    print("'B' Grade")
elif 70 <= score <= 79:
    print("'C' Grade")
elif 60 <= score <= 69:
    print("'D' Grade")
else:
    print("'F' Grade")