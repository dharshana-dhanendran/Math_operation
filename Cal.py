a = 10
b = 5
ch = int(input("Enter the choice (1:Add, 2:Subtract, 3:Multiply): "))

if ch == 1:
    print("Sum =", a + b)
elif ch == 2:
    print("Difference =", a - b)
elif ch == 3:
    print("Product =", a * b)
elif ch==4:
    print("Quotient =", a / b)
else:
    print("Invalid Choice")


