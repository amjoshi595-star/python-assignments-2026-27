#lambda function using reduce to accept list and return sum of all elements

from functools import reduce

add = lambda a,b:a+b

def main():
    data = list()

    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    rdata = reduce(add,data)

    print("Sum of all elements in list is :",rdata)

if __name__ == "__main__":
    main()

