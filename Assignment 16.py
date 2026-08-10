'''
Challenge: Optimize the function to handle large input numbers efficiently.

=====================================================
Description: Develop a function called is_prime that takes a positive integer as input
and returns True if it is a prime number, and False otherwise.
'''

def is_prime(n):
    if n<=1:
        return False # 0 and 1 are not prime numbers
    #check from 2 up to n-1
    for i in range(2, n):
        if n%i==0:
            return False #divisible by a number other than 1 and itself
    return True # no divisors found, so it is prime

#program
try:
    number = int(input("Enter a number: "))
    if is_prime(number):
        print("It's a prime number!")
    else:
        print("It's not a prime number!")
except ValueError:
    print("Please enter a valid number.")