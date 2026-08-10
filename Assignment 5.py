'''
Challenge: Implement error handling to ensure that the user enters a non-negative number for the time duration.

=======================================================
Input: Prompt the user to enter a time duration in hours.
Processing: Convert the time duration to minutes and seconds.
Output: Display the converted time duration in minutes and seconds.
'''

# Input section below
# Prompt the user to enter a time duration in hours

user_input = input("Enter time duration in hours: ")

# Convert to float
hours = float(user_input)
minutes = hours * 60
seconds = hours * 3600
if hours< 0:
    print("Time duration cannot be negative.")
else:
    #Processing
    # Output
    print("time in minutes: ",minutes)
    print("time in seconds: ", seconds)




