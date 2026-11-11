class bank:
  def __init__(self,acc_no,name,acc_type,balance):
      self.acc_no=acc_no
      self.name = name
      self.acc_type = acc_type
      self.balance = balance
  def deposit(self,amount):
      self.balance = self.balance + amount
      print("amount depositeed succefully")
  def withdraw(self,amount):
      if amount <=self.balance:  
         self.balance = self.balance - amount
         print("amount withdraw succefully")
      else:
         print("insufficient balance")
  def display(self):
   print("account number:",self.acc_no)
   print("Name:",self.name) 
   print("account type:",self.acc_type)
   print("balance:",self.balance)
b1=bank(101, "varsha", "saving", 5000)
b1.display()
b1.deposit(2000)
print("balance after deposit:",b1.balance)

b1.withdraw(1000)
print("balance after withdraw:",b1.balance)
