Marks1=int(input("Enter marks= "))

Marks2=int(input("Enter marks= "))

Marks3=int(input("Enter marks= "))

total_percentage=(Marks1+Marks2+Marks3)*100/300

if(total_percentage>=40 and Marks1>33 and Marks2>33 and Marks3>33):
  print("You are above the required Marks!",total_percentage)


else:
    print("You are fail",total_percentage)


print("********END OF PROGRAM********")