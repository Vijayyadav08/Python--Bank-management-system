class Bank:
    bname = "HDFC"
    loc = "Noida"
    IFSC = "HD00110"

    #Creation of object properties
    def __init__(self,cname,phno,addr,bal):
        self.cname = cname
        self.phno = phno
        self.addr = addr
        self.bal = bal
        
    #Fetching the information of class i.e, Bank
    @classmethod
    def bank_info(cls):
        print(f"Bank name is : {cls.bname}\nLocation is : {cls.loc}\nIFSC code is : {cls.IFSC}")
    
    #Changing the location of the Bank
    @classmethod
    def change_loc(cls):
        cls.loc = cls.get_address() #Implementation of static method
        print("Location is updated successfully..!!")
        cls.bank_info()


    def customer_info(self):
        print(f"Customer name - {self.cname}\nPhno - {self.phno}\nAddress - {self.addr}\nBalance - {self.bal}")

    
    def change_addr(self):
        self.addr = self.get_address() #Implementation of static method
        print("Address is updated successfully")
        self.customer_info()

    def deposite(self):
        self.bal += self.get_balance()
        print("Deposited successfully.")
        self.customer_info()

    def withdraw(self):
        amount = self.get_balance()
        if amount <= self.bal:
            self.bal -= amount
            print("Withdrawn successfully")
            print(f"Current balance is {self.bal} ")
        else:
            print("Insufficient blance")
            print(f"Current balance is {self.bal} ")
            self.withdraw()
            



    @staticmethod
    def get_address():
        address = eval(input("Enter the address : "))
        return address
    
    @staticmethod #To get the amount from the user
    def get_balance():
        balance = int(input("Enter the amount : "))
        return balance


    

c1 = Bank("Tom",987654321,'shadipur',10000)

while True:
    print("Enter 1 for Bank information\n" \
    "2 for customer information\n" \
    "3 for change the address\n" \
    "4 for deposite\n" \
    "5 for withdraw\n" \
    "6 for exit")
    choice = int(input("Enter the choice : "))
    if choice == 1:
        c1.bank_info()
        print("="*20)
    elif choice == 2:
        c1.customer_info()
        print("="*20)
    elif choice == 3:
        c1.change_addr()
        print("="*20)
    elif choice == 4:
        c1.deposite()
        print("="*20)
    elif choice == 5:
        c1.withdraw()
        print("="*20)
    elif choice == 6:
        print("Thank you")
        print("*"*20)
        break
    else:
        print("Invalid choice")
        print("="*20)


