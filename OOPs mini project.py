# Develop a banking system using OOP and file storage.
import csv
import os
FILE_NAME = os.path.join(os.path.dirname(__file__),"accounts.csv")
class BankAccount:
    def __init__(self,name,acc_no):
        self.name = name
        self.acc_no = acc_no
        self.__balance = 0
        self.transactions=[]

    def __str__(self):
        return f'Name: {self.name}, Account_no: {self.acc_no},balance: {self.get_balance()} '    

    def get_balance(self):
        return self.__balance
    
    def set_balance(self,value):
        if value >=  0:
            self.__balance = value
        else:
            return 'Invalid'    
    
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
        else:
            return 'Enter valid amount'    
        self.transactions.append(f'Deposited: {amount}')
        return f'Balance: {self.__balance}'

    def withdraw(self,amount):
        if  amount <= 0 :
            return 'Enter valid amount'
        elif amount > self.__balance:
            return 'Insufficient Balance'
        else:    
            self.__balance -= amount
            self.transactions.append(f"withdrew: {amount}")   
        return f'Your balance after withdrawal is: {self.__balance}' 



class Bank:

    def __init__(self):
        self.accounts = [] 
        self.load_accounts()
    

    def save_accounts(self):
        print('Saving accounts...')
        with open(FILE_NAME, 'w', newline='') as file: 
            writer = csv.writer(file)
            for account in self.accounts:
                data = [
                    account.name,
                    account.acc_no,
                    account.get_balance(),
                    "|".join(account.transactions)
                ]

                writer.writerow(data)
        
    def load_accounts(self):
        try:
            with open(FILE_NAME,'r',newline='') as file:
                reader = csv.reader(file)

                for row in reader:
                    if not row:
                        continue
                    name = row[0]
                    acc_no = int(row[1])
                    balance = int(row[2])
                    if len(row)>3:
                        transactions = row[3].split('|')
                    else:
                        transactions = []
                    account = BankAccount(name, acc_no)
                    account.set_balance(balance)
                    account.transactions = transactions
                    self.add_account(account) 

        except FileNotFoundError:
            print('No file found') 


    def create_account(self):
        name = input('Enter your name to create an account: ')
        acc_no = int(input('Enter your bank account number: '))
        existing = self.find_account(acc_no)
        if existing:
            print('Account number already existing')
        else: 
            bank_acc = BankAccount(name,acc_no)
            self.add_account(bank_acc)
            print('Account added successfully')
            self.save_accounts()


    def add_account(self,account):
        self.accounts.append(account)


    def find_account(self,acc_no):
        
        for account in self.accounts:
            if acc_no ==account.acc_no:
                return account
        
        return None
    

    def view_accounts(self):
        if not self.accounts:
            print('No accounts found!!')
            return
        for acc in self.accounts:
            print(acc) 

    def deposit_money(self):
        acc_no =int(input('enter the account number you want to deposit the money for: '))
        account = self.find_account(acc_no)
        if account:
            amount = int(input('enter the amount you want to deposit: ' ))
            print(account.deposit(amount))
            self.save_accounts()
        else:
            print('Account not found!!')

    def withdraw_money(self):
        acc_no =int(input('enter the account number you want to withdraw the money for: '))
        account = self.find_account(acc_no)
        if account:
            amount = int(input('enter the amount you want to withdraw: ' ))
            print(account.withdraw(amount))
            self.save_accounts()
        else:
            print('Account not found!!')

    def check_balance(self):
        acc_no =int(input('enter the account number you want to view the balance for: '))
        account = self.find_account(acc_no)
        if account:
           return f'Your balance is: {account.get_balance()}'
        else:
            print('Account not found')



bank = Bank()

while True:
    print('1. Create Account')
    print('2. View Accounts')
    print('3. Deposit Money')
    print('4. Withdraw Money')
    print('5. Check Balance')
    print('6. Exit')

    choice = int(input('Enter the option you wnat to operate on: '))    

    if choice == 1:
        bank.create_account()
    elif choice == 2:
        bank.view_accounts()
    elif choice == 3:
        bank.deposit_money()
    elif choice == 4:
        bank.withdraw_money()        
    elif choice == 5:
        print(bank.check_balance())
    elif choice == 6:
        bank.save_accounts()
        print('Exiting')
        break
    else:
        print('Invalid choice')




