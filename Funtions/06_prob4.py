#print recursive sum of  natural numbers Entered by user
def sum(n):
#
    return sum(n-1)+n
n=int(input("Enter number="))
print(sum(n))