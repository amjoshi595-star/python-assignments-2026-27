#lmabda function using filter to return string with length more than 5 from input

str_len = lambda a:len(a)>5

def main():
    data = list()

    inp = int(input("Enter number of strings in list :"))

    for i in range(inp):
        txt = input("Enter string :")
        data.append(txt)

    print("Entered list of strings is :",data)

    fdata = list(filter(str_len,data))

    print("String having length more than 5 is :",fdata)

if __name__ == "__main__":
    main()