# | ⭐⭐ 2        | **Bank Account System**        | Encapsulation, Getters/Setters, Object Interaction, Validation   

from pathlib import Path
import json

database = "bank_data.json"
data = []

if Path(database).exists():             #check if json file exists open the file and load the content in data 
    with open(database,"r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database, "w") as f:
        json.dump(data, f, indent=4)


class BankAccount:

    def create_Account(self, name, account_no, branch):
        self.__name = name
        self.__account_no = account_no
        self.__branch = branch
        self.__balance = 0

        for i in data:
            if i["account_number"] ==  self.__account_no:
                print("Account is already registered.")
                return
           
        data.append({
            "name": self.__name,
            "account_number": self.__account_no,
            "branch": self.__branch,
            "balance": self.__balance
        })
        print("Account created succesfully.")

        save()


    def deposit(self):
        Account_number = int(input("Enter your account number :- "))
        for i in data:
            if i['account_number'] == Account_number:
                self.__balance = int(input("Enter the account you diposit :- "))
                if self.__balance >= 0:
                    i['balance'] += self.__balance
                    print("Ammount diposite succesfully.")
                    save()
                    return
            
        print("this account dose not exists.")
                

    def widrawl(self):
        Account_number = int(input("Enter your account number :- "))
        for i in data:
            if i['account_number'] == Account_number:
                self.__balance = int(input("Enter the account you want to widrawl :- "))
                if i['balance'] < self.__balance:
                    print("Unsuficiant balance.")    
                else:
                    i['balance'] -= self.__balance
                    print("Ammount diposite succesfully.")
                    save()
                    return

        print("this account dose not exists.")


    def check_ballance(self):
        Account_number = int(input("Enter your account number :- "))
        for i in data:
            if i['account_number'] == Account_number:
                print(f"Your balance is {self.__balance} Rs.")
                return
           
        print("this account dose not exists.")

    def display_details(self):
        Account_number = int(input("Enter your account number :- "))
        for i in data:
            if i['account_number'] == Account_number:
                print(f"Name = {i['name']}")
                print(f"Account Number = {i['account_number']}")
                print(f"Branch = {i['branch']}")
                print(f"Balance = {i['balance']} Rs")
                return
            
        print("this account dose not exists.")


name = ""
account_no = 0
branch = ""

acc = BankAccount()


while True:

    print("Press 1 to create a account.")
    print("Press 2 to diposit.")
    print("Press 3 to widrawl.")
    print("Press 4 check ballance.")
    print("Press 5 to display details.")
    print("Press 6 to exit.")

    choice = int(input("Enter your choice :- "))

    if choice == 1:
        name = input("Enter your name :- ")
        account_no = int(input("Enter your account number :- "))
        branch = input("Enter your branch :- ")
        acc.create_Account(name, account_no, branch)
    elif choice == 2:
        acc.deposit()
    elif choice == 3:
        acc.widrawl()
    elif choice == 4:
        acc.check_ballance()
    elif choice == 5:
        acc.display_details()
    elif choice == 6:
        break
