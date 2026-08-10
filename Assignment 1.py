# Prompt the user to enter the principal amount
principal = float(input("Enter the principal amount: "))

#Ask the user to enter the interest rate
rate = float(input("Enter the interest rate (in percentage): "))

#Ask the user to enter teh time period
time = float(input("Enter the time period (in years): "))

###########
# PROCESSING

###########

#Calculate the simple interest
simple_interest = (principal * rate * time) / 100

###########
#OUTPUT
###########

print("The calculated simple interest is: ", simple_interest)