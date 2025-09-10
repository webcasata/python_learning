'''
Task 2: Create a Personalized Greeting
Problem Statement: Write a Python program that:
1.  Takes a user's first name and last name as input.
2.  Concatenates the first name and last name into a full name.
3.  Prints a personalized greeting message using the full name.
'''

#step 1 - Take user inputs
firstname = input('Enter your first name: ')
lastname = input('Enter your last name: ')

#print message
print('Hello,', firstname + " " + lastname,'! welcome to the Python program.')