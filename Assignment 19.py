'''
Challenge: Implement the sorting algorithm without using any built-in sorting functions.

====================================
Description: Develop a function called sort_list that takes a list of numbers as input and returns a new
list containing the same elements sorted in ascending order.

'''

def sort_list(numbers):
    return sorted(numbers)

user_data = input("Enter numbers separated by spaces: ")

numbers_list = [float(num) for num in user_data.split()]
sorted_numbers = sort_list(numbers_list)

# Show results
print("Original list:", numbers_list)
print("Sorted list:", sorted_numbers)