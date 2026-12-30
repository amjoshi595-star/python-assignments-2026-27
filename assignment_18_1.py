from functools import reduce

add = lambda a,b:a+b

def main():
    data = list()
    num = 0
    no = int(input("Enter number of elements in list :"))

    for i in range(no):
        num = int(input("Enter number :"))
        data.append(num)

    print("Entered list is :",data)

    rdata = reduce(add,data)

    print("Sum of all elements in list is :",rdata)

if __name__ == "__main__":
    main()