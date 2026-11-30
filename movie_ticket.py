# -----------------------------
# MOVIE TICKET BOOKING SYSTEM
# -----------------------------

# Dictionary (Movie : Ticket Price)
movies = {
    "1": ("Pushpa 2", 250),
    "2": ("Kalki 2898 AD", 300),
    "3": ("Stree 2", 200),
    "4": ("Saiyaara", 220)
}

# List to store booked tickets
bookings = []

# Set to store booked seats (unique)
booked_seats = set()

while True:

    print("\n========== MOVIE TICKET BOOKING ==========")
    print("1. View Movies")
    print("2. Book Ticket")
    print("3. View Booking")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # -----------------------------
    # View Movies
    # -----------------------------
    if choice == "1":

        print("\nAvailable Movies")

        for key, value in movies.items():
            print(key, ".", value[0], "- ₹", value[1])

    # -----------------------------
    # Book Ticket
    # -----------------------------
    elif choice == "2":

        print("\nSelect Movie")

        for key, value in movies.items():
            print(key, ".", value[0], "- ₹", value[1])

        movie_choice = input("Enter Movie Number: ")

        if movie_choice in movies:

            name = input("Enter Customer Name: ").title()

            seat = input("Enter Seat Number (A1, A2...): ").upper()

            if seat in booked_seats:
                print("Seat Already Booked!")

            else:

                quantity = int(input("Number of Tickets: "))

                movie_name = movies[movie_choice][0]
                ticket_price = movies[movie_choice][1]

                subtotal = quantity * ticket_price

                booked_seats.add(seat)

                # Tuple
                booking = (
                    name,
                    movie_name,
                    seat,
                    quantity,
                    ticket_price,
                    subtotal
                )

                # List
                bookings.append(booking)

                print("\nTicket Booked Successfully!")

        else:
            print("Invalid Movie Selection")

    # -----------------------------
    # View Booking
    # -----------------------------
    elif choice == "3":

        if len(bookings) == 0:
            print("No Bookings Found")

        else:

            print("\n========== BOOKING DETAILS ==========")

            grand_total = 0

            for ticket in bookings:

                print("------------------------------------")
                print("Customer :", ticket[0])
                print("Movie    :", ticket[1])
                print("Seat     :", ticket[2])
                print("Tickets  :", ticket[3])
                print("Price    : ₹", ticket[4])
                print("Subtotal : ₹", ticket[5])

                grand_total += ticket[5]

            # Discount
            if grand_total >= 1000:
                discount = grand_total * 0.10
            else:
                discount = 0

            total_after_discount = grand_total - discount

            gst = total_after_discount * 0.18

            final_bill = total_after_discount + gst

            print("------------------------------------")
            print("Total Amount      : ₹", grand_total)
            print("Discount          : ₹", discount)
            print("GST (18%)         : ₹", round(gst, 2))
            print("Final Bill        : ₹", round(final_bill, 2))

    # -----------------------------
    # Exit
    # -----------------------------
    elif choice == "4":

        print("\nThank You! Visit Again.")
        break

    else:
        print("Invalid Choice!")# -----------------------------
# MOVIE TICKET BOOKING SYSTEM
# -----------------------------

# Dictionary (Movie : Ticket Price)
movies = {
    "1": ("Pushpa 2", 250),
    "2": ("Kalki 2898 AD", 300),
    "3": ("Stree 2", 200),
    "4": ("Saiyaara", 220)
}

# List to store booked tickets
bookings = []

# Set to store booked seats (unique)
booked_seats = set()

while True:

    print("\n========== MOVIE TICKET BOOKING ==========")
    print("1. View Movies")
    print("2. Book Ticket")
    print("3. View Booking")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # -----------------------------
    # View Movies
    # -----------------------------
    if choice == "1":

        print("\nAvailable Movies")

        for key, value in movies.items():
            print(key, ".", value[0], "- ₹", value[1])

    # -----------------------------
    # Book Ticket
    # -----------------------------
    elif choice == "2":

        print("\nSelect Movie")

        for key, value in movies.items():
            print(key, ".", value[0], "- ₹", value[1])

        movie_choice = input("Enter Movie Number: ")

        if movie_choice in movies:

            name = input("Enter Customer Name: ").title()

            seat = input("Enter Seat Number (A1, A2...): ").upper()

            if seat in booked_seats:
                print("Seat Already Booked!")

            else:

                quantity = int(input("Number of Tickets: "))

                movie_name = movies[movie_choice][0]
                ticket_price = movies[movie_choice][1]

                subtotal = quantity * ticket_price

                booked_seats.add(seat)

                # Tuple
                booking = (
                    name,
                    movie_name,
                    seat,
                    quantity,
                    ticket_price,
                    subtotal
                )

                # List
                bookings.append(booking)

                print("\nTicket Booked Successfully!")

        else:
            print("Invalid Movie Selection")

    # -----------------------------
    # View Booking
    # -----------------------------
    elif choice == "3":

        if len(bookings) == 0:
            print("No Bookings Found")

        else:

            print("\n========== BOOKING DETAILS ==========")

            grand_total = 0

            for ticket in bookings:

                print("------------------------------------")
                print("Customer :", ticket[0])
                print("Movie    :", ticket[1])
                print("Seat     :", ticket[2])
                print("Tickets  :", ticket[3])
                print("Price    : ₹", ticket[4])
                print("Subtotal : ₹", ticket[5])

                grand_total += ticket[5]

            # Discount
            if grand_total >= 1000:
                discount = grand_total * 0.10
            else:
                discount = 0

            total_after_discount = grand_total - discount

            gst = total_after_discount * 0.18

            final_bill = total_after_discount + gst

            print("------------------------------------")
            print("Total Amount      : ₹", grand_total)
            print("Discount          : ₹", discount)
            print("GST (18%)         : ₹", round(gst, 2))
            print("Final Bill        : ₹", round(final_bill, 2))

    # -----------------------------
    # Exit
    # -----------------------------
    elif choice == "4":

        print("\nThank You! Visit Again.")
        break

    else:
        print("Invalid Choice!")











'''
Concepts Used
Concept	        Example in Project
Variables	choice, quantity, subtotal
Operators	+, -, *, >=
if-else	        Menu selection, discount, seat availability
while loop	Main menu runs continuously
for loop	Display movies and bookings
String	        Customer name, seat number
List	        bookings
Tuple	        Each booking stored as a tuple
Set	        booked_seats prevents duplicate seat bookings
Dictionary	movies stores movie names and prices
'''
