#hiring Proccess
# hire=6
# while hire>0:
#     skill=input("Tell us  the Skills")
#     project=int(input("How many project do you have done"))
#     if (skill=='Selenium' or skill=='python' or skill=='java' and project>=10):
#         print("you have Team lead")
#         hire-=1
#     else:
#         print("Better luck next time")    

#Theater Booking
#for seats in range(1,10):
seats=1
while seats<=10: #1<=10-->True
    amount=int(input("Tell us ticket price"))
    if amount>=190:
        print("Ticket Booked @",seats)
        seats+=1 # 1+=1=2
    else:
        print("Thank you")    

