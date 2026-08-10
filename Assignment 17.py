'''
Challenge: Optimize the function to handle large input lists efficiently.

==============================
Description: Develop a function called find_common_elements that takes two
lists as input and returns a new list containing elements that are common to both input lists.
'''

def find_common_elements(list1, list2):
    return list(set(list1) & set(list2))

user_list1 = [1, 2, 3, 5, 7, 8, 9]
user_list2 = [1, 6, 0, 3, 6, 8, 11]

result = find_common_elements(user_list1, user_list2)
print(result)
