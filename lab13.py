inventory = ["Shirt", "Jeans", "Shoes", "Jacket"]

print("Original Inventory:", inventory)

new_item = input("Enter item to add: ")
inventory.append(new_item)

print("After Adding:", inventory)

remove_item = input("Enter item to remove: ")

if remove_item in inventory:
    inventory.remove(remove_item)
else:
    print("Item not found")

print("After Removing:", inventory)

inventory.sort()

print("Sorted Inventory:", inventory)