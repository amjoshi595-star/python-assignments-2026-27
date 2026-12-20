#strings are by default immutable in Python because it can be used as keys in other datatypes.
#we cannot modify string variable as it throws TypeError

s = "ABC"

s[0] = "D" # TypeError