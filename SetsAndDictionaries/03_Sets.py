'''Set is a collection of distinct objects or non repetitive objects .

*if someone wants to understand clear they should study basics of  sets in mathematics (Suggestion)

*Properties of set
~Sets are unordered _ elements order does not matter 
~Sets are unindexed _ can not accessed by indexing
~There is no way to change items 
~you can't use duplicate values
'''

s={3,3,4,6}
print(s)#If you write many times same element output shows one times because it's non repetitive


#Operations
v={4,1,2,5}
print(v.union(s))#unions of both set

print(v.difference(s))#Returns elements in the first set but not in the second.

print(v.intersection(s))#Returns only common elements.

print(v.symmetric_difference(s))# Returns elements in either set but NOT in both.
print(len(v))# You can use to find length 

#Set Relations 
print(s.issubset(v))#checking set is subset of v or not answer will be true or false

print(s.isdisjoint(v))#Checks if two sets have no common elements.

print(s.issuperset(v))#Checks if s is super set of v answer will be given in boolean true and false 

