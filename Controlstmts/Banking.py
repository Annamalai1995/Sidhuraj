Acc_balance=150000
option=int(input("Tell us Option: 1.Deposit,2.Withdraw"))
Amount=int(input("Tell us Amount"))
if option == 1:
    Acc_balance+=Amount
    print("Deposit Successfully")
    print("Available Balance",Acc_balance) 

elif option == 2:
    if Amount <= Acc_balance:
        Acc_balance-=Amount
        print("WithDraw Successfully")
        print("Available Balance",Acc_balance) 
    else:
        print("Insufficient Balance")
else:
    print("Invalid Option") 
