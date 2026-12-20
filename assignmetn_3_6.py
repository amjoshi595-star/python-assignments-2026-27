# program to diplay data type, memory address and size of variable entered by user

from sys import getsizeof

value1 = input("Enter a value: ")

print("Data Type: ", type(value1))
print("Memory Address: ", id(value1))
print("Size: ", getsizeof(value1))

value2 = 35.5

print("Data Type: ", type(value2))
print("Memory Address: ", id(value2))
print("Size: ", getsizeof(value2))
