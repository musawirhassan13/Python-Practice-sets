a1=int(input("Enetr  number1= "))
a2=int(input("Enetr  number2= "))
a3=int(input("Enetr  number3= "))
a4=int(input("Enetr  number4= "))
if(a1>a2 and a1>a3 and a1>a4):
    print("number1 is the greatest Number!",a1)

elif(a2>a1 and a2>a3 and a2>a4):
    print("number2 is the greatest Number!",a2)

elif(a1>a2 and a3>a1 and a3>a4):
    print("number3 is the greatest Number!",a3)

elif(a4>a1 and a4>a2 and a4>a3):
    print("number4 is the greatest Number!",a4)

else:
    ("You Enter wrong identites")

print("End Of The Program!")