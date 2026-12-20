def sumN(no):
    total = 0
    for i in range(no,0,-1):
        total = total + i
    print(total)

def main():
    no1 = int(input("Enter number : "))

    sumN(no1)

if(__name__ == "__main__"):
    main()