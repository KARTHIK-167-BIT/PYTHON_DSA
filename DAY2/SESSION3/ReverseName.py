name=input("Enter name: ")
mid=len(name)//2
firstHalf=name[:mid]
SecondHalf=name[mid:]
firstHalfRev=firstHalf[::-1]
SecondHalfRev=SecondHalf[::-1]
a=firstHalfRev+SecondHalfRev
print(a)