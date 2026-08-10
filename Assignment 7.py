'''
Challenge: Handle cases where the user enters non-numeric input for the year and provide appropriate error messages.

===============================================
Input: Prompt the user to enter a year.
Processing: Determine whether the entered year is a leap year or not. A leap year is divisible by 4 but not by 100 unless it is also divisible by 400.
Output: Display whether the entered year is a leap year or not.
'''

#### Ask the user to input a year.
print("Please enter a year: ")
input_year = input()

### Check if the year is a leap year or not
while not input_year.isdigit() or int(input_year) <= 0:
    print("Invalid input. Please enter a numeric number: ")
    input_year = input("Enter the year here: ")
year = int(input_year)
if (year % 4 == 0 and not year % 100 == 0)or (year % 400 == 0):
    print("It is a leap year.")
else:
    print("It is not a leap year.")




