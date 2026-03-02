#Making a program to enter value and key from user 

d={}# make a empty dictionary 

n=input("Enter a friend name= ")
l=input("Enter field= ")
d.update({n:l})

n=input("Enter a friend name= ")
l=input("Enter field= ")
d.update({n:l})

n=input("Enter a friend name= ")
l=input("Enter field= ")
d.update({n:l})

n=input("Enter a friend name= ")
l=input("Enter field= ")
d.update({n:l})#We will add name and field using update method 
print(d)
#Remember if you write a name twice and repeats again key then it will show updated and once a time (output) but not effect on value it can be same 