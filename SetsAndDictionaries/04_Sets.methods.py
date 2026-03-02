#Methods of set
S=set()#Empty set 

s={3,4}
s.add(1)
s.add(2)
print(s)#we can insert values in set using add 

s.remove(2)
print(s)#delete items from a set
s.add(2)

s.discard(5)#Remove an item does not give an error if it's not found
print(s)

s.pop()
print(s)#Removes and returns a random element from a set

s.clear()#Remove All items and return empty set
print(s)

j={"Faris Ghazi","Ufq Arslan","Jahan Sikandar","Salar Sikandar"}
k={"Talya Murad","Hashim Kardar","Yarm"}
j.update(k)
print(j)#We can use update method to union the sets 

#if you want to copy the sets You should keep in mind it will form a new set not copy in same set
s=j.copy()#use copy() method to copy the function
print(s)