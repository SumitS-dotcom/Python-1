'''Challenge: Use a loop structure to compare characters from both ends of the string to determine whether it is a palindrome.

===================================
Description: Write a program that prompts the user to enter a string and then checks whether it is a palindrome.
A palindrome is a word, phrase, number, or other sequence of characters that reads the same forward and backward.
'''

user_input = input("Enter a word, phrase, or number: ")
#convert to lowercase, rem=move spaces, remove non-alphanumeric characters
#char.isalum() - keeps only letters and number and ignores punctuation and spaces
cleaned = ".".join(char.lower() for char in user_input if char.isalnum())

#Check if the cleaned string is the same forwards and backwards
#[::-1] - reverses the string for comparison
if cleaned == cleaned[::-1]:
    print("It is a palindrome!")
else:
    print("It's not a palindrome.")


