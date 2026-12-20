#predict output

s = "Python"

print(id(s))

s = s + "3"

print(id(s))

#the output will show 2 different addresses as both are stored in different locations. 
#second string will concat existing string in s and 3 and will store it in new address.