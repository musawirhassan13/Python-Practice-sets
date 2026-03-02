#write a program to calculate words in sentence entered by user that contain 20 characters or not!

a=input("Enter sentence: ")

if(len(a)<=20 and len(a)>0):
    print(f"sentence contain 20 or under the 20 words,{len(a)} words in sentence",)
else:
    print(f"sentence is too large,limit 20 words,{len(a)}words in sentence")