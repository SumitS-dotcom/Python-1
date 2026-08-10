'''
Challenge: Ensure that the user enters only a single character and handle cases where the input is not a letter.

=====================================================
Input: Ask the user to enter a single character.
Processing: Determine whether the entered character is a vowel (a, e, i, o, u) or a consonant.
Output: Display whether the entered character is a vowel or a consonant.
'''

#input
# prompt the user to enter an amount in USD
user_input = input("Enter an amount in USD: ")

# Conversion
USD = float(user_input)
euro = USD * 0.87

# output
print("The converted amount in Euro is: ", euro)




