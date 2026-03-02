#write a program to find a number that is present in list or not

w=[2,7,5,9,1000]

S=int(input("Enter number You want to find: "))
if(S in w):
    print(f"{S} is present in list")

else:
    print("Not matched with any number")