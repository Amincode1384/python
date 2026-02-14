# time work
class Employee:
    def __init__(self, name:str, salary:int,hours_work:int):
      self.name = name
      self.salary = salary
      self.hours=hours_work
    def calculation(self):
       if self.salary<0:
          print("Please enter a valid value.")
       else:
         return (self.salary*self.hours)*30

    def Overtime(self):
       x =self.hours*30
       y = (self.salary*self.hours)*30

       if x>=160:
          print("thise person have overtime")
          print (y+3500000)
       else:
          print("this person dont have overtime ")


       
person1= Employee("ali",10,50000)
print(person1.calculation())
person1.Overtime()
