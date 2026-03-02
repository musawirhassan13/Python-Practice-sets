#writing a program to store marks of 7 students and display entered by user 

Marks=[]
n1=int(input("Enter 1th student marks :"))
Marks.append(n1)
n2=int(input("Enter 2th student marks :"))
Marks.append(n2)
n3=int(input("Enter 3th student marks :"))
Marks.append(n3)
n4=int(input("Enter 4th student marks :"))
Marks.append(n4)
n5=int(input("Enter 5th student marks :"))
Marks.append(n5)
n6=int(input("Enter 6th student marks :"))
Marks.append(n6)
n7=int(input("Enter 7th student marks :"))
Marks.append(n7)

Marks.sort()

print(Marks)
