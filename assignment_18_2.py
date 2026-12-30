from functools import reduce

maxnum = lambda a,b:a if a>b else b

def main():
    data = list()
    num = 0
    no = int(input("Enter number of elements in list :"))

    for i in range(no):
        num = int(input("Enter number :"))
        data.append(num)

    print("Entered list is :",data)

    rdata = reduce(maxnum,data)

    print("Maximum number from given list is:",rdata)

if __name__ == "__main__":
    main()