import os
class BankManagementSystem:
    def __init__(self,filename="bank_data.txt"):
        self.filename=filename
        if not os.path.exists(self.filename):
            with open(self.filename,"w") as f:
                f.write("")

    def create_account(self,sccount_number,name,balance):
        with open(self.filename,"a") as f:
           f.write(f"{account_number},{name},{balance}\n")
           print("Account created succesfully!!")

    def view_account(self,account_number):
        with open(self.filename,"r") as f:
            for line in f:
                acc_no,name,balance=line.strip().split(",")
                if acc_no==account_number:
                    print(f"Account Number:{acc_no}\nName:{name}\nBalance:{balance}")
                    return
                print("Account not found!")

    def deposit_money(self,account_number,amount):
        lines=[]
        found=False
        with open(self.filename,"r") as f:
            for line in f:
                acc_no,name,balance=line.strip().split(",")
                if acc_no==account_number:
                    balance=str(float(balance)+float(amount))
                    found=True
                    lines.append(f"{acc_no},{name},{balance}\n")
                    if found:
                        with open(self.filename,"w") as f:
                            f.writelines(lines)
                        print("Deposit Sucessful!!")
                    else:
                        print("Account not found!!")

    def withdraw_money(self,account_number,amount):
        lines=[]
        found=False
        with open(self.filename,"r") as f:
            for line in f:
                acc_no,name,balance=line.strip().split(",")
                if acc_no==account_number:
                    if float(balance)>=float(amount):
                        if float(balance)>=float(amount):
                            balance=str(float(balance)-float(amount))
                            found=True
                        else:
                            print("Insufficient funds!")
                            return
                    lines.append(f"{acc_no},{name},{balance}\n")
                if found:
                    with open(self.filename,"w") as f:
                        f.writelines(lines)
                    print("Withdrawal sucessful!")
                else:
                    print("Account not found!!")

    def display_accounts(self):
        print("\nAccount List:")
        with open(self.filename,"r") as f:
            for line in f:
                acc_no,name,balance=line.strip().split(",")
                print(f"{acc_no}|{name}|{balance}")

if __name__=="__main__":
    bank=BankManagementSystem()
    while True:
        print("\n1.Create Account")
        print("\n2.View Account")
        print("\3.Deposit Money")
        print("\4.Withdraw Money")
        print("\n5.Display All")
        print("6.Exit")
        choice=input("Enter choice:")
        if choice=='1':
            acc_no=input("Enter Account Number:")
            name=input("Enter name:")
            balance=input("Enter Intial Balance:")
            bank.create_account(acc_no,name,balance)
        elif choice=='2':
            acc_no=input("Enter Account Number:")
            bank.view_account(acc_no)
        elif choice=='3':
            acc_no=input("Enter Account Number:")
            amount=input("Enter Amount to Deposit:")
            bank.deposit_money(acc_no,amount)
        elif choice=='4':
            acc_no=input("Enter Account Number:")
            amount=input("Enter Amount to Withdraw:")
            bank.withdraw_money(acc_no,amount)
        elif choice=='5':
            bank.display_accounts()
        elif choice=='6':
            print("Exiting...Thank You!")
            break
        else:
            print("Invalid Choice! Please try again.")
            
            

                       
                      
                        
                

 
                            
            
