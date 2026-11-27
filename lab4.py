product_name = input("Enter product name: ")

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total_price = price * quantity

invoice = str(total_price)

print("\n------ INVOICE ------")
print("Product Name:", product_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Amount:", invoice)
print("---------------------")

print("Price Type:", type(price))
print("Quantity Type:", type(quantity))
print("Invoice Type:", type(invoice))