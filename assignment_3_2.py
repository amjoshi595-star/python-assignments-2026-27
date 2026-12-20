#difference between function with and without parameters

#function with parameters :
#function with parameters is a function that takes one or more inputs (parameters) when it is called. 
# These parameters can be used within the function to perform operations or calculations.

#function without parameters :
#function without parameters is a function that does not take any inputs when it is called.
# Such functions typically perform a specific task or calculation without requiring external data.

# e.g. of function with parameters:

def addition(num1,num2):
    sum = num1 + num2
    return sum

value1 = int(input("Enter first number: "))
value2 = int(input("Enter second number: "))

result = addition(value1, value2)

print("Result : ", result)

# e.g. of function without parameters:

def welcome():
    print("Welcome to Machine Learning with Python !")

welcome()