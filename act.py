def total_calc(bill_amnt, trip_prc):
    total = bill_amnt * (1 + 0.1 * trip_prc)
    total = round(total, 2)
    print(f"Please pay Rs {total}")

total_calc(150, 20)