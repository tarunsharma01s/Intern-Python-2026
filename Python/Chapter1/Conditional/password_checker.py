"""  
<6 chars - Weak
6-10 chars - Medium
>10 chars - Strong
"""

password = "f12121kyrh"

if len(password) < 6:
    print("Weak Password")
elif len(password) < 10:
    print("Medium Password")
else:
    print("Strong Password")