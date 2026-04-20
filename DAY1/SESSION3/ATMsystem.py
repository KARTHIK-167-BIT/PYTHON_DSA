balance=int(input("Enter the balance amount:"))
amount=int(input("Enter the amount to withdraw:"))
type=int(input("Enter your account type 1.Savings 2.current:"))
if type==1 and balance>amount:
    if amount<=50000:
        if balance-amount>500 and amount%100==0:
            print("Withdraw successfully",amount)
            print("balance:",balance-amount)
        elif amount%100!=0:
            print("Enter correct amount")
        else:
            print("Failed! balance must be 500")
    else:
        print("Limit is 50000rs")
if type==2 and balance>amount:
    if amount%100==0:
        if amount>=25000:
            print("amount withdraw successfully")
            print("balance",(balance-amount)-50)
