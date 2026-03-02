#find a highest number from three numbers enter by user using function
a=int(input("Enter first number="))
b=int(input("Enter 2nd number="))
c=int(input("Enter 3rd number="))
def max(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c
print("Largest number is",max(a,b,c))