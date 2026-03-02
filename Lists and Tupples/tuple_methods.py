#methods and operations using tuple 
a=(1,2,4,5,6,7,4,4,4,4,4,3)

s=a.count(4)
print(len(a))#tells length of the tuple 

Repeated=a*2
print(Repeated)#Repeated the tuple

print(s)#count tell us How many times came this element


m=(1,3.4,4)

n=m.index(3.4)
print(n)#index tells us where is over number

print(1 in m)# use in method to check if value is given or not

print(min(m))# use to find minimum in tuple
print(max(m))#use to find maximum in tuple 

#unpacking the tuple
Musawir=("Musawir",1,5)
a,b,c=Musawir
print(a,b,c)

#Adding two tuples
c1=(1,"a",5)
c2=(2,"b",3)
c3=c1+c2
print(c3)