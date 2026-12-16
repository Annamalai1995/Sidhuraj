#NESTED IF 


#ATM WITHDRAW 
# pin=int(input("Enter ATM PIN"))
# if pin==1411:  #outer if 
#     print("Correct Pin Welcome")
#     Acc_bal=25000
#     amount=int(input("Enter withdraw Amount"))
#     if amount <=Acc_bal: #inner if
#         print("Withdraw Successfully")
#         print("Available Balance:",Acc_bal-amount)
#     else:
#         print("Insuffcient  Balance")

# else:
#     print("INCORRECT PIN ")
#     print("Thank you Vist again")

#BONUS OF EMPLOYEE
experience=int(input("Enter the Experience:"))
salary=int(input("Enter Salary:"))
if experience >=6:
    print("Eligible for Bonus")
    if salary >=60000:
        print("Bonus is 15000")
    else:
        print("Bonus is 10000 only")    
else:
    print("Not Eligible for Bonus")        