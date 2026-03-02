# Write a Python program that takes an integer as input from the user and prints whether the number is positive, negative, or zero using if-else

a=int(input("Enter any number:"))

if a==0:
    print("zero")
    
elif a<0:
    print("Nagative")
    
elif a>0:
    print("Positive")
    
else:
    print("Error!")
# if You want to check the even or odd
if a%2==0:
    print("Even")
else:
    print("Odd")
    