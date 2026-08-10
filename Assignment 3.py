'''
Challenge: Provide feedback to the user based on their BMI category (e.g., underweight, normal weight, overweight, obese).

===============================
Input: Prompt the user to enter their weight in kilograms and height in meters.
Processing: Calculate the BMI using the formula: BMI = Weight / (Height^2).
Output: Display the calculated BMI.
'''
from numpy.random import normal

#the input section solution is below
#Prompt the user to enter their weight
weight_input = input("Enter your weight in kilos: ")

#Prompt the user to enter their height
height_input = input("Enter your height in meters: ")

#Conversion to float is calculated below

weight =float(weight_input)
height = float(height_input)

#Calcualte the BMI Procession below
bmi = weight / (height ** 2)

# Output below
print("The BMI is: ", bmi)

if bmi < 18.5:
    print("underweight")
elif bmi >=18.5 and bmi <= 24.9:
    print("normal")
elif bmi >=25 and bmi <=29.9:
    print("overweight")
else:
    print("obese")


