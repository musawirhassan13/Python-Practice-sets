#remove the word from list and strip at same time

def rem(l,word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n
l=["Musawir","Salar","Hashim kh","kh"]
print(rem(l,"kh"))