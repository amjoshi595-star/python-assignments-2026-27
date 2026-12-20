#user defined function:
#It is a program written by user which does not exist in Python's library or third party library.
#It is created to perform set of tasks which are used frequently in the program.

#function to accept 2 numbers and return their multiplication

def multiply(num1, num2):
    
    mult = num1 * num2
    return mult

value1 = int(input("Enter first number: "))
value2 = int(input("Enter second number: "))

result = multiply(value1, value2)

print("Result : ", result)