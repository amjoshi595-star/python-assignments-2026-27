#lambda function using reduce to return min from from input list

from functools import reduce

minnum =lambda a,b:a if a<b else b

def main():
    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    rdata = reduce(minnum,data)

    print("Minimum no from list is :",rdata)

if __name__ == "__main__":
    main()