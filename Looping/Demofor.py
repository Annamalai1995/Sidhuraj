#   1 < 5
#O/P 1 2 3 4 
#for 
# for name in "Sidhuraj":
#     print(name)

#orders 
# quality=[200,500,400,600,800]   #list 
# total=0
# for price in quality:
#     total+=price
# print("Total",total)

#Even NUmber:
# evenn=[2,5,15,12,24,36,3,1]
# for i in evenn:
#     if i%2==0:
#         print("Even no",i)
#     else:
#         print("Odd no",i)    


#tables:
# table=int(input("Tables Use Number"))
# for i in range(1,12):
#     print(f"{table}*{i}={table*i}")




#shopping Mall billing process    
Total=0
for i in range(1,6):
    print("/n Product",i)
    product_name=input("Tell us Product Name")
    product_price=float(input("Tell us Product Price"))
    product_Quantity=int(input("Tell us Product Quantity "))
    
    amount=product_price* product_Quantity
    if amount >=3000:
        discount=amount * 5/100
    elif amount >=5000:
        discount=amount * 10/100
    elif amount >=10000:
        discount=amount * 15/100 
    else:
        discount=0
    after_discount=amount-discount
    gst=after_discount * 18/100
    final_amount=after_discount+gst
    Total=Total+final_amount
    print("Product",product_name)
    print("Amount",amount)
    print("Discount",discount)
    print("GST",gst)
    print("Final Amount",final_amount)
print("\n -------FINAL BILL----")
print("Total Shopping Amount",Total)    


    

