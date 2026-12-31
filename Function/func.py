#ATM using withdraw 
# def withdraw(Acc_bal,amount):
#     if amount <= Acc_bal:
#         Acc_bal=Acc_bal-amount
#         print("Withdraw successfullyy")
#         print("Ava_Bal",Acc_bal)
#     else:
#         print("Insufficient Balance")
# withdraw(150000,25000)
# withdraw(160000,170000)            


#with return 
# #EB BILL CALCULATE
# def Bill(units):
#     if units <= 100:
#         bill=units * 5
#     elif units <=200:
#         bill = units * 10 
        
#     elif units <= 600:
#         bill = units * 15 
#     else:
#         bill = units * 0
#     return bill
          
# amount=Bill(350)
# print("Electricity Bill",amount)

# #Shopping Discount:
# def discount(price):
#     if price >= 6000:
#         discount_amount=price * 0.30
#     else:
#         discount_amount=price * 0.5
#     final_price=price-discount_amount
#     return final_price
# result=discount(4500)
# print("Final PRICE",result)        

#function with parameter

def prompt(qual,ref):
    if qual == 'ug' and ref == 'HR':
        print("You are hired in team lead")
    elif qual =="pg" and ref == 'TeamLead':
        print("you are hired in Project manager")
    else:
        print("you are hired in Associate Engineer")
prompt(qual='ug',ref='HR')
prompt('ug','HR')
prompt(ref="TeamLead",qual='pg')
                