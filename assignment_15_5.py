#lambda function using reduce to return max from from input list

from functools import reduce

maxnum =lambda a,b:a if a>b else b

def main():
    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    rdata = reduce(maxnum,data)

    print("Maximum no from list is :",rdata)

if __name__ == "__main__":
    main()