print("Welcome to the tip claculator")
bill = float(input("What was the total bill: "))
tip_given = int(input("How much tip would u like to give 10,12,15 ?: "))
total_person = int(input("In how many people u want to split your bill : "))
total_tip = (tip_given*bill)/100
total_bill = total_tip+bill;
print(f"Each person should pay: {total_bill/total_person}")