print("Welcome to the Discount calculator ")
bill = float(input("enter your total bill amount: "))
Discount = int(input("enter the total Discount applicable : "))
total_Discount = (Discount*bill)/100
total_bill = bill-total_Discount
print(f"The total amount you have to pay after the Discount is: {total_bill}")