customer_name = input("Enter customer name: ")
garment_name = input("Enter garment name: ")
price = float(input("Enter price of one garment: "))
quantity = int(input("Enter number of garments: "))

total = price * quantity

print("\n========== SHOP BILL ==========")
print("Customer Name:", customer_name)
print("Garment Name:", garment_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Amount:", total)
print("================================")