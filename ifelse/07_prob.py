#write a program to find post is about to someone or not enter by user

post=input("Enter posted words: ")
name=input("Enter name you want to check: ")

if(name in post):
    print(f"Post is about {name}")
else:
    print(f"post is not about {name}")