#what if we have same number as str, integer, and float what will be length ,let's see

s=set()
s.add("2")
s.add(2.0)
s.add(2)
print(s)
#youy will see output will be{'2',2.0}why? it's simple because in python 1==1.0 is true 
print(len(s))