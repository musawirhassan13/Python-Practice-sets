# write grades of students
s=input("Enter Student name:\n")
r=input("Enter roll number:\n")

m=int(input("Enter your Marks: "))
if(m<=100 and m>=90):
    print(f"{s} {r} got grade Ex")
elif(m<90 and m>=80):
    print(f"{s} {r} got grade A")
elif(m<80 and m>=70):
    print(f"{s} {r} got grade B")
elif(m<70 and m>=60):
    print(f"{s} {r} C")
elif(m<60 and m>=50):
    print(f"{s} {r} D")
else:
    print(f"You are Fail {s} {r} ")
    
