#finding double space 
a="Musawir is  Good boy!"

print(a.find("  "))
#replacing the double spaces to one space

a=a.replace("  ", " ")
print(a)

#splitting the sentence into words 

words = a.split()
print(words)
