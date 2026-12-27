#program with lamda function using map to accept list of numbers and return list of squares

sqr = lambda a:a**2

def main():
    data = list()

    inp = int(input("Enter number of inputs :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    mdata = list(map(sqr,data))

    print("Square of all numbers in the list is :",mdata)


if __name__ == "__main__":
    main()