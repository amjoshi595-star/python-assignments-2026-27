# difference between return and print()

# Return will send the result of business logic written inside the function when called 
# and it can be stored in a variable or used in another function.
# The default value of Return is 'None'.

# Print() will diplay the text written inside it on console but will be return the result of 
# business logic written inside the function. Also, it cannot store any value inside it.
# It is a inbuild function of Python to diplay text on console.

# e.g. of function with return:

def addition(num1,num2):
    sum = num1 + num2
    return sum

value1 = int(input("Enter first number: "))
value2 = int(input("Enter second number: "))

result = addition(value1, value2)

print("Result : ", result)

# e.g. of function with print():

def welcome():
    print("Welcome to Machine Learning with Python !")

welcome()