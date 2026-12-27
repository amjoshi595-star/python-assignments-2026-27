#lambda function using reduce to return prodcut of all numbers

from functools import reduce

prod =lambda a,b:a*b

def main():
    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    rdata = reduce(prod,data)

    print("Product of all numbers is :",rdata)

if __name__ == "__main__":
    main()