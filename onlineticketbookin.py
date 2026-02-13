total_seats = 50

print("Total seats available:", total_seats)

while total_seats > 0:
    try:
        tickets = input("Enter number of tickets to book (or type 'exit' to stop): ")

        if tickets.lower() == "exit":
            print("Booking stopped by user.")
            break

        tickets = int(tickets)   # May raise ValueError

        if tickets <= 0:
            raise Exception("Number of tickets must be greater than zero.")

        if tickets > total_seats:
            raise Exception("Not enough seats available.")

        total_seats -= tickets

        print("Booking successful.")
        print("Seats remaining:", total_seats)

    except ValueError:
        print("Invalid input. Please enter a number.")

    except Exception as e:
        print("Error:", e)

if total_seats == 0:
    print("All seats are booked.")