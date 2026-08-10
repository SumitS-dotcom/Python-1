'''
Challenge: Implement error handling to ensure that the user enters valid marks (between 0 and 100) for each subject.

=================================================
Input: Ask the user to enter their marks for three subjects.
Processing: Calculate the average of the marks. Determine the grade based on the average:
90 and above: A
80-89: B
70-79: C
60-69: D
Below 60: F
Output: Display the calculated grade.
'''

### Ask the user to enter marks for three subjects.
marks1 = float(input("Enter marks for subject 1 (0-100): "))
marks2 = float(input("Enter marks for subject 2 (0-100): "))
marks3 = float(input("Enter marks for subject 3 (0-100): "))

## calculate the average
average = (marks1 + marks2 + marks3) / 3

# Decide the grade based on the average
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# show results
print("Grade:", grade)




