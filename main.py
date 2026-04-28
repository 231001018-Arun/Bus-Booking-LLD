from passenger import Passenger
from database import source,destination,timing_of_bus,ticket_status
from schedule import schedule
from route import Route
from booking import Booking
from cancel import Cancel


class Mainwork:
    def getFare(self,source,destination):
        if Route.source=='chn' and Route.destination=='mdr':
            print("The fare is 1000rs")
        if Route.source=='mdr' and Route.destination=='tri':
            print("The fare is 450rs")
        if Route.source=='tri' and Route.destination=='cov':
            print("The fare is 700rs")
        if Route.source=='cov' and Route.destination=='mdr':
            print("The fare is 850rs")


    def getschedule(point):
        for key,val in timing_of_bus.items():
            if val=='chn' or val=='mdr':
                print("Your Schedule is around 8.30 AM")
            if val=='kov':
                print("Your Schedule is around 9.30 AM")
            if val=='tri':
                print("Your Schedule is around 10.30 PM")


    def searchbus(val):
        if self.val in source:
            print("The bus available for the source is ")
            print(source[val])
        else:
            print("There is no bus available for the location")


    def bookticket(pass1):
        ticket_status.append(pass1)
        Booking.status=True
        print(Booking)


    def confirm():
        ans="True" if Booking.status else "False"
        print(ans)
    

    def boardingpass(souce,desti,date):
        return f"The boarding pass for the Name :{Passenger.name} and ID: {Passenger.pid} is: TNBUSTRAVEL{Passenger.pid}{date}"
    

    def calculaterefund(tim1,tim2):
        diff=tim1-tim2
        if diff==0:
            print("No refund")
        elif diff<0:
            print('Invalid time detais . No refund will be processed ')
            return 
        elif diff>24:
            print('90 percent refund will be given ')
        elif diff>12 and diff<=24:
            print('75 percent refund will be given')
        elif diff>6 and diff<=12:
            print('50 percent refund will be given')
    
mainwork=Mainwork()
while True:
    print("Welcome to Bus reservation system! We are Glad to Have you here!!")
    print("Please enter your name:")
    name=input()
    print("please Enter your mobile no:")
    phone=int(input())
    if len(str(phone))>10:
        print("Enter a valid phone no")
        break
    print("Enter your Email")
    email=input()
    print("Enter the location you want to get picked up")
    val=input()
    print("enter destiation ")
    pass1=input()
    print("Enter Date")
    date=input()
    print
    print("Menu")
    print("1 for searching the bus")
    print("2 for book ticket")
    print("3 for Confirm")
    print("4 for boardingpass")
    print("5 for confirming the ticket")
    print("6 for fare")
    print("7 for cancel if you want")
    print("8 for the refund amount")
    choice=int(input())
    if choice==1:
        mainwork.searchbus(val)
    elif choice==2:
        mainwork.bookticket(pass1)
    elif choice==3:
        mainwork.confirm()
        print("Enter Timing start")
        tim1=int(input())
        print('Enter the crnt time')
        tim2=int(input())
    elif choice==4:
        mainwork.boardingpass(val,pass1,date)
    elif choice==5:
        mainwork.confirm()
    elif choice==6:
        mainwork.getFare(val,pass1)
    elif choice==7:
        refundper=int(input())
        if int>0:
            print("Ticket cancelled")
        else:
            print("Not cancelled")
    elif choice==8:
        mainwork.calculatefund(tim1,tim2)
    elif choice>8:
        print("Invalid")
        
        
        

    
    


    
        
    
    
            
        
    
    

            
          
            
        

