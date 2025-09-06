'''
1:Create account(name,account_num,balance,)generate random account number, if user have promo bala +2000
'''
import random
class BankAccount:
    promo_prize = 2000

    def __init__(self, name, balance, has_promo=False, isAdmin=False, isfrezze=False, message=False , msg=False):
        if has_promo == True:
            balance += self.promo_prize
        self.fullname=name
        self.account_nums=random.randint(1000000000, 9999999999)
        self.total_bal = balance
        self.Admin = isAdmin
        self.frozen= isfrezze
        self.notif=message
        self.mail=msg

    def notification(self):
        if self.notif==True and self.mail==False:
            return "sms notification"
        elif self.mail==True and self.notif==False:
            return "mail notification"
        elif self.notif==True and self.mail==True:
            return "sms, mail notification"
        else:
            pass
            

    def frezze(self):
        if self.Admin == True:
            if self.frozen == True:
                return f"account {self.account_nums} has been frozen"
        else:
            return "You do not have access to freeze this account"

    def deposit(self, amount):
        if self.frozen:
            return self.frezze()
        else:
            if amount > 0:
                self.total_bal += amount
                return f"{self.total_bal}, {self.notification()}"
            else:
                return "Invalid amount"
        
    def withdraw(self,amount):
        if self.frozen==False:        
            if amount <= self.total_bal:
                self.total_bal -= amount
                return f"Withdraw successful, {self.notification()}"
            else:
                return "Insuffient funds"
        else:
            return "your account is frozen and can not withdraw!"

    def transfer(self, recipent, amount):
        if amount <= self.total_bal:
            self.withdraw(amount)
            if self.withdraw:
                recipent.deposit(amount)
                return f"transfer successful, {self.notification()}"
            else:
                return "withdrawal not successful"
            
        else:
            return "Insuffient funds"


    
zainab = BankAccount("zainab", 1000, isAdmin=True, isfrezze=False, message=False, msg=True)
bob = BankAccount("bob", 2000)

print(zainab.transfer(bob,10))



