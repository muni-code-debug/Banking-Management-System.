import csv
import sys
from dotenv import load_dotenv
import os    
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

sys.path.append(r'C:\Users\munisai kasetty\OneDrive\Desktop\python program\projects\EMAIL')
from singleEmailSend import SingleEmailSender
accounts = {1234:"1234" , 12345:"12345"}


users = {1234:{'username':"sai",'email':"munisaikasetty@gmail.com",'balance':1020},
         12345:{'username':"muni",'email':"muni@gmail.com",'balance':1030}
         }
def login(account_no:int, password:str)->bool:
    with open("users.csv","r") as file:
        reader = csv.DictReader(file)
        for row in reader:
                if row["account_no"] == str(account_no) and row["password"] == str(password): 
                  return True
    return False
def register(username:str, email:str, password:str, balance:int)->bool:
        with open("users.csv", "r")as f:
            count = len(f.readlines())
        account_no = 1000 + count    
        with open("users.csv", "a", newline="") as file:
            writer_obj = csv.writer(file)
            writer_obj.writerow([account_no,username,email,balance])
        with open("account.csv","a", newline="") as acc_file:
            acc_writer = csv.writer(acc_file)
            acc_writer.writerow([account_no,password])
        return f"account created successfully. your account number is {account_no}"
        
        
def get_balance(account_no):
    with open ("users.csv", "r") as f:
        reader =  csv.DictReader(f)
        for row in reader:
            if row["account_no"] == str(account_no):
                return row["balance"]    
    return "account not found"
    
def withdraw(account_no, withdraw_amount):
    rows = []
    result = "account not found"
    user_email = ""

    with open("users.csv","r") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            if row["account_no"] == str(account_no):
                if int(row["balance"]) >= withdraw_amount:
                    row["balance"] = int(row["balance"]) - withdraw_amount
                    user_email = row["email"]
                    result = f"Withdrawn Rs.{withdraw_amount}!"
                else:
                    result = "insufficient balance"
            rows.append(row)

    with open("users.csv","w",newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    if user_email:
        try:
            SingleEmailSender(user_email, "Withdrawal Alert", f"You withdrew Rs.{withdraw_amount}")
            print("Email sent!")
        except Exception as e:
            print(f"Email error: {e}")

    return result

    return result
def deposite(account_no:int,deposit_amount:int)->str:
    if account_no in users:
        deposite_amount = users[account_no]['balance']
        if deposite_amount > deposit_amount:
            users[account_no]['balance'] +=deposit_amount
            #to_email = input("enter receiver email: ")
            SingleEmailSender(to_email=users[account_no]['email'], subject="deposite alert", body=f"You have deposited Rs.{deposit_amount}.current balance is rs.{users[account_no]['balance']}")
            return f"rs.{deposit_amount} deposited successfully and remaining balance is {users[account_no]['balance']}"
            #return f"{deposit_amount} deposited successful and current balance is{users[account_no]['balance']}"
        else:
            return "insufficient funds"
    else:
        return "account not valid"    
        
    pass
def transfer(from_account:int,to_account:int,transfer_amount:int)->str:
    if from_account in users and to_account in users:
        if transfer_amount > 0:
            if users[from_account]['balance'] >= transfer_amount:
                users[from_account]['balance'] -= transfer_amount
                users[to_account]['balance'] += transfer_amount
                SingleEmailSender(to_email=users[from_account]['email'], subject="transfer alert", body=f"You have transferred Rs.{transfer_amount}.current balance is rs.{users[from_account]['balance']}")
                return f"rs.{transfer_amount} transferred successfully and remaining balance is {users[from_account]['balance']}"
                #return f"{transfer_amount} transfered successfully and remaining is in sender account {users[from_account]['balance']}"
            else:
                return "insufficient balance in sender account"
        else:
            return "insufficient amount"
    else:
        return "no"


def ministatement(account_no:int)->str:
    print("ministatement page")
    pass
def logout():
    print("logout page")
    pass


##main
if __name__=="__main__":
    print("welcome to the small scale bank")
    print("select your operation:\n1. login \n 2. register")
    choice = int(input("select your operation:")) 
    
    if choice == 1:
        account = int(input("enter your account number:"))
        password = input("enter your password:")
        login_val = login(account_no = account, password = password)
        while login_val:
            print("select your operation : \n 1.get balance \n 2. withdraw \n 3. deposite\n 4. transfer\n 5. ministatement\n 6.logout")
            choice = int(input("select your operation choice:"))
            if choice == 1:
               print("current balance:",get_balance(account_no=account))
            elif choice == 2:
                amount = int(input("enter withdraw amount:"))
                print(withdraw(account_no=account,withdraw_amount = amount ))
            elif choice == 3:
                amount = int(input("enter a deposit amount"))
                print(deposite(account_no = account,deposit_amount = amount))
            elif choice == 4:
                to_acount = int(input("enter a transfer account number"))
                amount = int(input("enter a transfer amount"))
                print(transfer(from_account = account, to_account = to_acount, transfer_amount = amount))

            elif choice == 5:
                
                account_no = account
            elif choice ==6:
                logout()
            else:
               print("select valid operation(1-6)")   
    elif choice == 2: 
      username = input("enter your username:")
      email = input("enter your email:")
      password = input("enter your password:")
      initial_deposit = int(input("enter initial deposit amount:"))
      balance = initial_deposit

      print(register(username=username,email=email,password=password,balance=initial_deposit))
    else:
      print("please select the valid operation")      