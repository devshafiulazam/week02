balance = 25000
correct_pin = "1234"
tries = 0

while tries < 3:
    pin = input("Enter PIN: ")
    if pin == correct_pin:
        break
    tries += 1
    left = 3 - tries
    if left > 0:
        print(f"Wrong PIN. {left} attempts left.")
    else:
        print("Your card is blocked.")
        exit()

while True:
    print(f"\nCurrent balance: {balance} Tk")

    while True:
        amount = int(input("Enter amount to withdraw (0 to cancel): "))

        if amount == 0:
            print("Transaction cancelled.")
            break
        elif amount > 20000:
            print("Maximum withdrawal limit is 20000 Tk.")
        elif amount > balance:
            print("Insufficient balance.")
        elif amount % 500 != 0:
            print("Amount must be a multiple of 500.")
        else:
            note_1000 = amount // 1000
            note_500 = (amount % 1000) // 500
            balance -= amount

            print("\n--- Receipt ---")
            print(f"Withdrawn: {amount} Tk")
            print(f"1000 Tk notes: {note_1000}")
            print(f"500 Tk notes: {note_500}")
            print(f"Remaining balance: {balance} Tk")
            break

    again = input("\nAnother transaction? (y/n): ").lower()
    if again != "y":
        print("Thank you.")
        break