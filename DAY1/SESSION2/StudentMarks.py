marks=int(input("Enter total marks"))
if marks>=90 and marks<=100:
    print("Distinction with grade A+")
elif marks>=80:
    print("Distinction with A")
elif marks>=70:
    print("First Class with B+")
elif marks>=60:
    print("Second Class with B")
elif marks>=35:
    print("Pass with C")
else:
    print("Fail")