area = lambda a,b=3.14:a*a*b

def main():
    rad = int(input("Enter radius :"))

    ans = area(rad)

    print("Area of circle is :",ans)

if __name__ == "__main__":
    main()