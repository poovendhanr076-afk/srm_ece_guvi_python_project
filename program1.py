a = input("Enter a character: ")
if a.isalpha():
    print("It is an alphabet.")
elif a.isdigit():
    print("It is a number.")
elif len (a)>1:
    print("invalid character")
else:
    print("It is a special character.")
