tuition_fee = float(input("Enter tuition fee: "))
exam_fee = float(input("Enter examination fee: "))
activity_fee = float(input("Enter activity fee: "))
transport_fee = float(input("Enter transport fee: "))

total_fee = tuition_fee + exam_fee + activity_fee + transport_fee

print("Total Fee:", total_fee)

discount = float(input("Enter scholarship/discount amount: "))
final_fee = total_fee - discount

months = int(input("Enter number of months: "))
total_amount = final_fee * months

installments = int(input("Enter number of installments: "))
installment_amount = final_fee / installments

print("Fee after discount:", final_fee)
print("Total fee for", months, "months:", total_amount)
print("Each installment:", installment_amount)