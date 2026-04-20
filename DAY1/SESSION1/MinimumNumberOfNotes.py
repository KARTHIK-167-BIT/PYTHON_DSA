amount=int(input("Enter the amount: "))
notes=[100,50,20,10,5,2,1]
def countNotes(amount):
    count=0
    for note in notes:
        while amount>=note:
            amount-=note
            count+=1
    return count
print("Minimum number of notes required:", countNotes(amount))