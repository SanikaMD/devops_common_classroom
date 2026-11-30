#--------------------------
# BUS TICKET BOOKING SYSTEM 
#---------------------------

#dictionary,list,tuple,if-else,loop,operators

'''----- BUS TICKET BOOKING SYSTEM --------------

                                    1. view buses
                                    2.book ticket
                                    3.view booking
                                    4.exit

                                    enter your choice/input : 2

enter passenger name: Sanika

available buses

                                    1 - p to m =$500
                                    2 - p to n = 800
                                    3 - p to h = 700

select bus : 2
enter no. of seats : 2

ticket booked successfully!
total amount = 1600 '''

#dic

buses ={        
#   key : list (place,amount)
    1:("pune to mumbai",500),
    2:("pune to nagpur",800),
    3:("punr to hyderabad",700)
    }

#list to store booking
booking=[] #blank
#   1=key   ("pune to mumbai",500)=value [key][1]
# 4:("pune to solapur",700,"200km","4hr")

while True:

        print("\n----- BUS TICKET BOOKING SYSTEM --------------")
        print("1. view buses \n2.book ticket\n3.view booking\n4.exit")

        choice = int (input("enter your choice/input : "))

        ##=====================
        #VIEW BUSES
        #==================

        if choice==1:

            print("\nAvailable buses")
            for key in buses:
                print(buses[key][0],"-  $",buses[key][1])

        #===============
        #book ticket
        #=================

        elif choice==2:
            name =input("enter passenger name:")

            print("available buses")
            for key in buses:
                print(buses[key][0],"-  $",buses[key][1])
            bus=int(input("select bus :"))
            

            if bus in buses:
                seats=int(input("enter no. of seats :"))
                amount = buses[bus][1]*seats
        #tuple
                ticket=(name,buses[bus][0],seats,amount)

                #list
                booking.append(ticket)
                
                print("ticket booked successfully!")
                print("total amount of tickets",amount)
            else:
                print("invalid bus no.")
            
        ##end

        #===============
        #view booking
        #=================
        elif choice==3:
            if len(booking)==0:
                print("No booking found")
            else:
                print("\n============BOOKING DETAILS=========")

                for ticket in booking:
                    print("========================")
                    print("Passenger :",ticket[0])
                    print("route  :",ticket[1])
                    print("No. of Passenger/seats  :",ticket[2])
                    print("Amount  :",ticket[3])


        #===============
        #exit
        #=================
        elif choice==4:
            print("TQ")
            break
else:
    print("invalid choice")

