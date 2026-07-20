


#Bus ticket
seats = 8
while seats>0:
    print("Available seats:", seats)
    book = input("Do you want to book a seat? (yes/no): ")
    
    if book == "yes":
        seats -= 1
        print("Ticket booked successfully.")
    else:
        print("No ticket booked.")
print("No seats available.")
        