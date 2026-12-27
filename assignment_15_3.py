#lambda function using filter() which accept list and returns odd numbers

odd = lambda a:(a%2 == 1)

def main():

    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered numbers are :",data)

    fdata = list(filter(odd,data))

    print("List of odd numbers from input is :",fdata)

if __name__ == "__main__":
    main()