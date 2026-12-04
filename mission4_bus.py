route = "Dhaka -> Chattogram"
total_seats = 40
seats_left = total_seats
ticket_price = 800

sold_tickets = 0
total_income = 0

print(f"Bus Counter ({route})")

while True:
    print("\n1. Buy Ticket")
    print("2. Check Remaining Seats")
    print("3. Today's Summary")
    print("4. Close Counter")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        if seats_left == 0:
            print("Housefull!")
            continue

        qty_input = input("How many tickets? ").strip()
        if not qty_input.isdigit() or int(qty_input) == 0:
            print("Invalid number of tickets.")
            continue

        qty = int(qty_input)

        if qty > seats_left:
            print(f"Sorry, only {seats_left} seats left.")
            continue

        p_type = input("Passenger type (regular/student/child): ").strip().lower()

        if p_type == "regular":
            discount_rate = 0
        elif p_type == "student":
            discount_rate = 0.20
        elif p_type == "child":
            discount_rate = 0.50
        else:
            print("Invalid passenger type.")
            continue

        base_total = qty * ticket_price
        discount_amount = base_total * discount_rate
        final_price = base_total - discount_amount

        bulk_discount = 0
        if qty >= 5:
            bulk_discount = 100
            final_price -= bulk_discount

        final_price = int(final_price)
        seats_left -= qty
        sold_tickets += qty
        total_income += final_price

        print("\n--- Receipt ---")
        print(f"Route         : {route}")
        print(f"Tickets       : {qty} ({p_type})")
        print(f"Total Payable : {final_price} Tk")
        print("---------------")

        if seats_left == 0:
            print("Housefull!")

    elif choice == "2":
        if seats_left == 0:
            print("Housefull! 0 seats left.")
        else:
            print(f"Remaining seats: {seats_left}")

    elif choice == "3":
        print(f"\nTickets sold : {sold_tickets}")
        print(f"Total income : {total_income} Tk")

    elif choice == "4":
        print("\n--- Final Summary ---")
        print(f"Total tickets sold : {sold_tickets}")
        print(f"Total income       : {total_income} Tk")
        print(f"Remaining seats    : {seats_left}")
        print("Counter closed.")
        break

    else:
        print("Please enter a valid option.")