print(" VRL BUS TICKET BOOKING SYSTEM ")

seats = 5

while seats > 0:
    print("\nAvailable Seats:", seats)

    book = input("Do you want to book a seat? (Yes/No): ")

    if book in ["yes", "Yes", "YES"]:
        name = input("Enter Passenger Name: ")
        seats = seats - 1

        print("\nTicket Booked Successfully!")
        print("Passenger Name:", name)
        print("Seat Number:", seats + 1)
        print("Seats Left:", seats)

    elif book in ["no", "No", "NO"]:
        print("\nThank You! Visit Again.")
        break

    else:
        print("Invalid Input!")

if seats == 0:
    print("\nSorry! All seats are booked.")