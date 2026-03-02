#spam messages 
a1="Click this"
a2="Subscribe my channel"
a3="ugly"
a4="earning platform"

comment=input("Enter comment=")

if((a1 in comment) or (a2 in comment) or (a3 in comment) or (a4 in comment)):
    print("Spam message")

else:
    print(comment)