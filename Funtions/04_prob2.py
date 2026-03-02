#fehernite to celsius 

def f_to_c(f):
    return 5*(f-32)/9
f=int(input("Enter fehernite to covert celsius="))
c=f_to_c(f)
print("Celsius is",round(c,2))