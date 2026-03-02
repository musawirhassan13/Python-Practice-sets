#write a program to find large number from four numbers  Entered by user 
a=int(input("Enter number 01:"))
b=int(input("Enter number 02:"))
c=int(input("Enter number 03:"))
d=int(input("Enter number 04:"))

if a>b and a>c and a>d:
    print(f"{a} is largest number")
elif b>a and b>c and b>d:
    print(f"{b} is largest number")
elif c>a and c>b and c>d:
    print(f"{c} is largest number")
else:
    print(f"{d} is largest number")

print("FROM ",a,b,c,d)