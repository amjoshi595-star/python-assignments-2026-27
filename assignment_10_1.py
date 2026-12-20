def table(no):
    sum = None
    for i in range(1,11,1):
        sum = no * i
        print(sum)

def main():
    no1 = int(input("Enter number : "))

    table(no1)

if(__name__ == "__main__"):
    main()