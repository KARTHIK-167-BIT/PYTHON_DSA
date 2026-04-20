units=int(input("Enter the number of units consumed: "))
def calculateBill(units):
    if units<=100:
        return units*1.50
    elif units>100 and units<=200:
        return (100*1.50)+(units-100)*2.50
    elif units>200:
        return (units-200)*4.00
    else:
        return 0
    

print("Electricity bill amount:", calculateBill(units))