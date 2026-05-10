#show balance 
#deposite
#withdraw
def show_balance():
    print(f"your balnce is {balance}")
    
def deposit():
    amount = float(input("enter a amountto be deposit:"))
    if amount > 0:
        print(amount)
        return amount
    else:
        print("unable")    
    return 0
    
def withdraw():
    amount = float(input("enter amount how to be witrhdraw:"))
    if amount > 0:
        print(amount)
        return amount
    else:
        print("unable")
    return 0
    

balance = 0
is_running = True


while is_running:
    print("Banking program")
    print("1.show_balance")
    print("2.deposit")
    print("3.withdraw")
    print("4.exit")

    choice = input("enter your choice (1-4):")

    if choice == "1":
        show_balance()
    elif choice == "2":
        balance += deposit()
    elif choice == "3":
        balance -= withdraw()
    elif choice == "4":
        #is_running = False
        print("bye")
    else:
        print("please enter valid choice")


print("thank you")        





