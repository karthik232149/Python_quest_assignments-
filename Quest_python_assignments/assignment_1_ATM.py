#ASSIGNMENT  BANK ATM CONSOLE APPLICATION
balance = 1000
while True:
    print("\n1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance =", balance)
    elif choice == 2:
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful")
        else:
            print("Enter a positive amount")
    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount or insufficient balance")
    elif choice == 4:
        print("Thank you")
        break
    else:
        print("Invalid choice")