#lambda function using filter() which accept list and returns even numbers

evn = lambda a:(a%2 == 0)

def main():

    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered numbers are :",data)

    fdata = list(filter(evn,data))

    print("List of even numbers from input is :",fdata)

if __name__ == "__main__":
    main()