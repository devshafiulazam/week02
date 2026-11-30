customer_name = input("Enter customer name: ").strip()
units = float(input("Enter total units consumed: "))

for _ in range(1):
    if units < 0:
        print("Unit Not will benegative. Try again.")
        units = float(input("Enter total units consumed: "))


if units < 0:
    print("Unit negative still. Exiting.")
else:
    demand_charge = 50.0
    energy_cost = 0.0
    slab = []

    if units == 0:
        energy_cost = 0.0
    elif units <= 75:
        c1 = units * 5.0
        energy_cost = c1
        slab.append(f"1-75 units: {units:g} x 5 = {c1:.2f}")
    elif units <= 200:
        c1 = 75 * 5.0
        u2 = units - 75
        c2 = u2 * 7.0
        energy_cost = c1 + c2
        slab.append(f"1-75 units: 75 x 5 = {c1:.2f}")
        slab.append(f"76-200 units: {u2:g} x 7 = {c2:.2f}")
    elif units <= 300:
        c1 = 75 * 5.0
        c2 = 125 * 7.0
        u3 = units - 200
        c3 = u3 * 8.0
        energy_cost = c1 + c2 + c3
        slab.append(f"1-75 units: 75 x 5 = {c1:.2f}")
        slab.append(f"76-200 units: 125 x 7 = {c2:.2f}")
        slab.append(f"201-300 units: {u3:g} x 8 = {c3:.2f}")
    else:
        c1 = 75 * 5.0
        c2 = 125 * 7.0
        c3 = 100 * 8.0
        u4 = units - 300
        c4 = u4 * 10.0
        energy_cost = c1 + c2 + c3 + c4
        slab.append(f"1-75 units: 75 x 5 = {c1:.2f}")
        slab.append(f"76-200 units: 125 x 7 = {c2:.2f}")
        slab.append(f"201-300 units: 100 x 8 = {c3:.2f}")
        slab.append(f"300+ units: {u4:g} x 10 = {c4:.2f}")

    subtotal = energy_cost + demand_charge
    vat = subtotal * 0.05
    total_bill = subtotal + vat
    print("         ELECTRICITY BILL RECEIPT")
    print(f"Customer Name : {customer_name}")
    print(f"Total Units   : {units:g}")

    if len(slab) > 0:
        for line in slab:
            print("  " + line)
    else:
        print("  No units consumed (0 units)")


    print(f"Energy Cost   : {energy_cost:.2f}")
    print(f"Demand Charge : {demand_charge:.2f}")
    print(f"VAT (5%)      : {vat:.2f}")
    print(f"Total Bill    : {total_bill:.2f}")
