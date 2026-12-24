#program to accept input and print count of digits
def chk_pallindrome(val):
    rev = "" 
    
    for i in val:
        rev = i + rev

    if (val == rev):
        return True
    else:
        return False

    
def main():
    num = input("Enter number :")

    ans = chk_pallindrome(num)

    if ans == True:
        print("Entered number",num,"is a pallindrome")
    else:
        print("Entered number",num,"is not a pallindrome")

if __name__ == "__main__":
    main()