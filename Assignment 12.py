'''
Challenge: Use nested loop structures to print the pattern efficiently and neatly.
Allow the user to specify the character used for the pattern.

=========================================
Description: Develop a program that prompts the user to enter the number of rows
for a pattern and then prints a pattern of asterisks (*) in the form of a right triangle.
'''

### As the user to enter teh number of rows
rows_input = input("Enter the number of rows for the triangle: ")

#Check of the input os a number
if rows_input.isdigit():
    rows = int(rows_input)

    # loop from 1 to the number of rows
    for i in range(1, rows + 1):
        print("*" * i)
else:
    print("Please enter a positive whole number.")