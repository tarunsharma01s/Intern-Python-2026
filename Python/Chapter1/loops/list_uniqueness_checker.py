# # Problem: Check if all elements in a list are unique. If a duplicate is found, exit the loop and print the duplicate.

# items = ["apple", "banana", "orange", "apple", "mango"]
# for item in items:
#     if items.count(item) > 1:
#         print("Duplicate items found:",item)
#         print("Quantity:",items.count(item))
#         break
        
#     else:
#         print("Duplicate items are not found!")

items = ["apple", "banana", "orange", "apple", "mango"]

unique_item = set()

for item in items:
    if item in unique_item:
        print("Duplicate: ", item)
        break
    unique_item.add(item)