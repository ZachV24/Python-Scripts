print("Welcome to the tip calculator!")

#takes the total bill amount
bill = float(input("What was the total bill? $"))

#takes the integer value of what percentage of the bill you want to tip
tip = int(input("What percentage tip would you like to give? 10 12 15 "))

#how many people are splitting it?
people = int(input("How many people to split the bill? "))

#turn the tip value into a percentage
tip_as_percentage = tip / 100

#calculate the total amount that's getting tipped and getting the total bill by adding them together
total_tip_amount = bill * tip_as_percentage
total_bill = bill + total_tip_amount

#rounding it to the 2nd decimal spot ex: 123.45
round(total_bill, 2)

#showing what each person should pay by division
print(f"Each person should pay: ${total_bill / people}")
