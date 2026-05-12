# Name: Aidan
# Assignment: Compound Interest
# Reflection: I liked how this was a step up from last assignment which felt pretty straightforward, whereas with this one I definitely had to think more about the formula and how to get it to work.
# I struggled with the "amount formula" and how to get to to calculate correctly while also keeping in mind how to format everything
# () Was needed so that everything in the parentheses would be calculated first so that the result could be multiplied by the Principal variable last

fPrincipalAT = float(input("Enter the starting principal: "))
fRateAT = float(input("Enter the annual interest rate: "))
iYearlyCompoundsAT = int(input("How many times per year is the interest compounded? "))
iYearsAT = int(input("For how many years will the acount earn interest?: "))

sDecimalRateAT = fRateAT / 100

fAmountAT = fPrincipalAT * (1 + sDecimalRateAT / iYearlyCompoundsAT)**(iYearlyCompoundsAT * iYearsAT )

print(f"At the end of {iYearsAT} years you will have $ {fAmountAT:,.2f}")
