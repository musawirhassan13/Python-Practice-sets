#CHECK IF NAME STARTS WITH 'p' IN LIST

s=["pakistan","india","china","palastine"]

for name in s:
    if(name.startswith("p")):
        print(f"Hello {name}")

#if we get input 
s=input("Enter Your Name=")

for name in s:
    if(name.startswith("M")):
        print(f"Hello {s}, Welcome to coding World")
