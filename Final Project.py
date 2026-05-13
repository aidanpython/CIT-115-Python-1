# Name: Aidan
# Assignment: Final Project
# Reflection: I liked the culmination of everything that we learned being put to use. It feels rewarding to see these skills come together in a way that can have real world uses. Specifically, I liked working with ElIf as it helped to structure this project and provided a good framework when nessecary.
# Even though on the surface it seems pretty straightforward, I struggled a lot with the code for the notepad and getting it to work properly.
# I can say that I learned to have a pretty good understanding of Python this semester. Although the program can be pretty annoying/finicky, I feel as though I have a good foundation when it comes to coding. While functions and lists threw my knowledge for a loop (unintended) I feel like the very basic groundwork of simply knowing where/how to plug variables in is enough to you through a lot of what coding has to offer, and is what was able to help me get through the bulk of this assignment.


def produceStatementAT():
    balanceAT = 0.0
    transactionsAT = []
    runningAT = True

    while runningAT:
        print("\nWelcome to Aidan's Python Mini Banking System")
        print("1. Deposit Money\n2. Withdraw Money\n3. Check Balance\n4. View Transaction History\n5. Calculate and Apply Interest\n6. Exit")

        choiceAT = input("Choose an option (1-6): ").strip()

        if choiceAT == '1':
            try:
                amountAT = float(input("Enter deposit amount: "))
                if amountAT > 0:
                    balanceAT = balanceAT + amountAT
                    transactionsAT.append(f"Deposited:  ${amountAT:,.2f}")
                    print(f"Deposit Successful! New balance: ${balanceAT:,.2f}")
                else:
                    print("Enter a number > 0")
            except ValueError:
                    print("Insufficient funds.")

        elif choiceAT == '2':
            try:
                amountAT = float(input("Enter withdrawal amount: "))
                if amountAT > 0:
                    if amountAT <= balanceAT:
                        balanceAT = balanceAT - amountAT
                        transactionsAT.append(f"Withdrawal:  ${amountAT:,.2f}")
                        print(f"Withdrawal Successful! New balance: ${balanceAT:,.2f}")
                    else:
                        print("Insufficient funds.")
                else:
                    print("Enter a number that is > 0")
            except ValueError:
                print("Please enter a valid value.")

        elif choiceAT == '3':
            print(f"Current balance: ${balanceAT:,.2f}")

        elif choiceAT == '4':
            print("Transaction History:")

            for itemAT in transactionsAT:
                print(itemAT)

        elif choiceAT == '5':
            try:
                rate = float(input("enter interest rate: "))

                interestAT = balanceAT * (rate / 100)
                balanceAT = balanceAT + interestAT
                transactionsAT.append(f"Interest Applied: ${interestAT:,.2f}")
                print(f"Interest applied! ${interestAT:,.2f} New balance: ${balanceAT:,.2f}")
            except ValueError:
                Print("Please enter a valid value.")

        elif choiceAT == '6':
            file = open("atBankStatement.txt", "w")
            file.write("Aidan's Python Mini Banking System\n")

            if len(transactionsAT) > 0:
                file.write(f"Transaction History:\n")
                for itemAT in transactionsAT:
                    file.write(f"{itemAT}\n")

                file.write(f"Number of transactions:  {len(transactionsAT)}\n")
                file.write(f"Ending Balance:  ${balanceAT:,.2f}\n")

            else:
                file.write("Number of transactions: 0.\n")
                file.write(f"Ending Balance: {BalanceAT:,.2f}\n")
                

            file.close()
            print("Thank you for using the banking system. Statement Generated. Goodbye!!!!!")
            runningAT = False
                        

produceStatementAT()
                
