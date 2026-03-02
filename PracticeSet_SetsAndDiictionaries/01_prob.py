#Create an Dictionary of English words to translated in urdu by user access

a=input("Enter a word=")
Enur={
    "Enthusiastic":"purjosh",
    "Ubiquitous":"Mojuda",
    "Book":"Kitab",
    "Terrible":"Khatrnak",
    "Homoaogous":"aik jesa"
}

print(Enur[a])

#if there is no word in Dictionary it will give you an error and if you don't want error you should use condition .get() method lets see

'''
# Fetching translation using get()
tran = Enur.get(a, "Not found")
print(f"Translation of '{a}' is: {tran}")
'''