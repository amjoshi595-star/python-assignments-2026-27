#program to check vowel or consonent
def chk_alphabet(val):
    vowel = ("A","E","I","O","U","a","e","i","o","u")
    for i in vowel:
        if(val == i):
            return "Vowel"
            break
    else:
        return "Consonent"

    

def main():
    txt = input("Enter alphabet :")

    ans = chk_alphabet(txt)

    print("It is a",ans)


if __name__ == "__main__":
    main()
