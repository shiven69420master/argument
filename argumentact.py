def total_calc(bill_amount, tip_perc):
    tip=(tip_perc/100)*bill_amount
    total=bill_amount+tip
    total=round(total, 2)
    print("You need to pay $", total)

total_calc(500, 90)
total_calc(67, 23)
    