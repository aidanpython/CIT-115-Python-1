#Name: Aidan
#Assignment: Compound Loops 2
#Reflection: I liked the callback to a previous assignment, having to rework and make a more practical version of it with our newfound knowledge
#: I struggled with some of the errors. I ended up not being able to practically figure out how to loop upon letter usage which is something I will have to work on post-submission.
#: The difference between for and while loops is in determining when to stop
#: I used while loops for this assignment
#: 1. I learned how to effectively use loops 2. I learned about compounding interest 3. I learned how to practically use loops for an everyday use

import sys

try:
    DepositAT = float(input("What is the original deposit (positive value): "))
    RateAT = float(input("What is the interest rate (positive value): "))
    MonthsAT = float(input("What is the number of months (positive value): "))


    goalAT = -1
    while goalAT < 0:
        goalAT = float(input("What is the goal amount (can enter 0 but not negative): "))
        if goalAT < 0:
            print("Input must be 0 or greater")

except ValueError:
    print("Input must be a positive numeric value")
    sys.exit()



CurrentBalanceAT = deposit
MonthlyRateAT = (rate / 100) / 12
TotalMonthsAT = 0

while CurrentBalanceAT < goal or TotalMonthsAT < MonthsAT:
    TotalMonthsAT += 1
    InterestAT = CurrentBalanceAT * MonthlyRateAT
    CurrentBalanceAT += InterestAT

    if TotalMonthsAT <= MonthsAT:
        print(f"Month: {TotalMonthsAT:>2} Account Balance is: $ {CurrentBalance:,.2f}")

print(f"It will take: {TotalMonthsAT} months to reach the goal of $ {goal:,.2f}")
