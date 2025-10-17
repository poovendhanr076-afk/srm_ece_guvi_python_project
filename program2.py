a = int (input("Enter units consumed : "))
if a<=100:
    print("The total electricity bill is : ",a*5)
elif a<=200:
    print("The total electricity bill is : ",a*7)
else:
    print("The total electricity bill is : ",a*10)