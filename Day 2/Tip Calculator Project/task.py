print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
answer = (bill + bill * tip / 100) / people
print(f"Each person should pay: ${round(answer,2)}")
print("Thank you for your help!")
