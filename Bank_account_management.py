#Problem 3: Bank Account Management System
#Intermediate
#Scenario: A bank wants to maintain customer accounts.
'''Requirements:
- Create a BankAccount class.
- Store account number, holder name and balance.
- Maintain bank name as a class variable.
- Track total accounts.
- Use __slots__.
- Implement deposit, withdrawal and balance enquiry methods.'''
class BankAccount:
    #class variables
    Bank_name = "HDFC"
    Total_accounts = 0
    __slots__ = ["account_number", "holder_name", "balance"]
    def __init__(self,account_number,holder_name,balance):
        self.account_number = account_number 
        self.holder_name = holder_name
        self.balance = balance 
        BankAccount.Total_accounts+=1
        #validating the account holder name
        #conditions:account holder name must be present in string format
        #condition no:2-->account holder not empty ""
        #we need to write the invalid condition
        if not isinstance(holder_name,str) or not holder_name.strip():
            raise ValueError("account holder name must be present in string format!")
        #validating the account balance
        if isinstance(balance,bool) or not isinstance(balance,(int,float)):
            raise ValueError("balance must be present numeric format")
        if balance<0:
            raise ValueError("Balance must be greater than zero(non-negative)")
        #validating the account number
        #condition:1-->account number must be present in string format
        #condition no:2-->account number must be consist 12 characters
        #condition no:3-->account number not present in boolean format
        if (not isinstance(account_number,str) or len(account_number)!=12 or not account_number.isdigit()):
            raise ValueError("Invalid Account number")
    #now creating the method to deposit the amount in the account
    def deposit_amount(self,amount):
        if (isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0):
            raise ValueError("Invalid deposit amount")
        else:
            self.balance+=amount
            print("Amount is deposit successfully in the bank account!")
    #creating the another method to withdraw the amount from the bank balance
    def withdraw_amount(self,amount):
        if (isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0):
            raise ValueError("Invalid deposit amount")
        elif self.balance <amount:
            print("Insufficient balance\n Please check your bank balance!")
        else:
            self.balance -= amount
            print("Amount is withdraw from the bank account sucessfully!")
    #creating a another to display the bank balance
    def display_balance(self):
        return self.balance
    #creating a another method to display the details
    def display_details(self):
        print("Name of the Bank is:",BankAccount.Bank_name)
        print("Name of the account holder is:",self.holder_name)
        print("account number of the account holder is:",self.account_number)
        print("Bank balance of the account holder is:",self.balance)
        print("Number of accounts bank consist:",BankAccount.Total_accounts)
    #now creating the method 
account_1 = BankAccount("123456789131","shiva",5000)
account_2 = BankAccount("131123456789","raju",6000)
print(account_1.balance)
print(account_1.account_number)
account_1.withdraw_amount(4000)
print(account_1.display_balance())
account_1.display_details()
