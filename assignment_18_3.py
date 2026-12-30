from functools import reduce

min_num = lambda a,b:a if a<b else b

def main():
    data = list()
    num = 0
    no = int(input("Enter number of elements in list :"))

    for i in range(no):
        num = int(input("Enter number :"))
        data.append(num)

    print("Entered list is :",data)

    rdata = reduce(min_num,data)

    print("Minimum number from given list is:",rdata)

if __name__ == "__main__":
    main()