def evnno(no):
    for i in range(1,(no+1),1):
        if(i % 2 == 0):
            print(i)


def main():
    no1 = int(input("Enter number :"))

    evnno(no1)

if(__name__ == "__main__"):
    main()