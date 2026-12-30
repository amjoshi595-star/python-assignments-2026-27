num = int(input("Enter number :"))

for i in range(num+1):
    for j in range(i):
        print("*",end=" ")
    print()