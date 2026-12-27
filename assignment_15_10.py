#lambda function using filter to return count of even no.s from given list

evn = lambda a:(a%2 ==0)

def main():
    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered list is :",data)

    fdata = list(filter(evn,data))
    res = len(fdata)

    print("Count of even numbers from list is :",res)

if __name__ == "__main__":
    main()

