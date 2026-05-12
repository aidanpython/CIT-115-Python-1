#Name: Aidan
#Assignment: Real Estate with Lists
#Reflection: I liked that this assignment was a little more laid back than some of the previous ones while having a practical use.
# I struggled with the formulas and getting the loops to cooperate.
# A list is a data type that stores multiple items in one variable
# A list could be used on the Inter Plantary Weights assignment for reduced repetition and overall ease/organization

def getFloatInputAT(prompt):
    while True:
        userInputAT = input(prompt)
        if userInputAT.replace('.', '', 1).isdigit():
            value = float(userInputAT)
            if value > 0:
                return value
        print("Input a number that is greater than 0.")

def getMedianAT(salesListAT):
    salesListAT.sort()
    n = len(salesListAT)
    mid = n // 2
    if n % 2 == 0:
        return (salesListAT[mid - 1] + salesListAT[mid]) / 2
    else:
        return salesListAT[mid]

def printSummaryAT(salesListAT):
    total = sum(salesListAT)
    avg = total / len(salesListAT)
    med = getMedianAT(salesListAT)
    comm = total * 0.03
    
    print(f"Minimum:       ${min(salesListAT):15,.2f}")
    print(f"Maximum:       ${max(salesListAT):15,.2f}")
    print(f"Total:         ${total:15,.2f}")
    print(f"Average:       ${avg:15,.2f}")
    print(f"Median:        ${med:15,.2f}")
    print(f"Commission:    ${comm:15,.2f}")

def main():
    propertySalesAT = []
    while True:
        value = getFloatInputAT("Enter property sales value: ")
        propertySalesAT.append(value)
        
        cont = input("Enter another value Y or N: ").strip().upper()
        if cont == "N":
            break
            
    propertySalesAT.sort()
    for i, val in enumerate(propertySalesAT, 1):
        print(f"Property {i} ${val:15,.2f}")
        
    printSummaryAT(propertySalesAT)

if __name__ == "__main__":
    main()


