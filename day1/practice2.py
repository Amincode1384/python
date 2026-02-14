# account bank 


class Bank:
    def __init__(self, name, balance):
      self.name = name
      self.balance = balance

    def deposit(self):
     amount = int(input("💰 مبلغ واریزی را وارد کنید: "))
     self.balance += amount
     print(self.balance)


    def withdraw(self):
     amount = int(input("💸 مبلغ برداشتی را وارد کنید: "))
     if self.balance<amount:
          print("😥موجودی شما کافی نیست")
     else:
         self.balance-=amount
         print(self.balance)

name=input("please enter your name: ")
balances= int(input("pleaes enter your balance your account: "))
person=Bank(name , balances)

person.deposit()