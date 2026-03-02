''' Write a program to find out whether student is passed or failed,
if it requires a total of 33% and 33% in each subject to pass 
assume three subject as an input from the user  
'''

marks1=int(input("Enter marks of subject 1="))
marks2=int(input("Enter marks of subject 2="))
marks3=int(input("Enter marks of subject 3="))
#for calculating total percentage

Total_Percentage= (100*(marks1+marks2+marks3))/300

if(Total_Percentage>=33 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are passed and your Total percentage is=",Total_Percentage)
    
else:
    print("You are failed")
    