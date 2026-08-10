'''
Challenge: Implement error handling to ensure that the length and width entered by the user are positive numbers.

=================================
Input: Ask the user to enter the length and width of a rectangle.
Processing: Calculate the area of the rectangle using the formula: Area = Length * Width.
Output: Display the calculated area of the rectangle.
'''

# Prompt the user to enter length
length = float(input("Enter a positive number for length in meters: "))

 # Prompt the user to enter width
width = float(input("Enter a positive number for width in meters: "))

#check if the length and width is positive
if length> 0 and width > 0:
    # Calculate the area
    area = length * width
    print("The calculated area is: ", area)
else:
    print("Error: The number must be positive . Please try again.")
