num = int(input("Enter number :"))

res = 1

for i in range(num,1,-1):
    res = res * i

print("Factorial :",res)