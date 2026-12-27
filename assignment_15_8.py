#lambda function using filter to return numbers divisible by 3 & 5 from given list

div = lambda a:a%3 == 0 and a%5 == 0

def main():
    data = list()
    inp = int(input("Enter no. of elements in list :"))

    for i in range(inp):
        no = int(input("Enter number :"))
        data.append(no)

    print("Entered numbers are :",data)

    fdata = list(filter(div,data))

    print("Numbers divisible by 3 & 5 from given list :",fdata)

if __name__ == "__main__":
    main()