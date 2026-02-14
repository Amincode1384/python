# status of cars


class car:
 cars_number=0   


 def __init__(self, name, price):
      self.name = name
      self.price = price
      self.status = False
      car.cars_number+=1

 def start(self):
    if self.status==True:
       print("your car was on please stop")
    else:
     self.status=True
     print(f"your car {self.name} is starting")


 def off(self):
    if self.status==True:
       print(f"your car {self.name} is off ")
    else:
       print(f"your car was off")



print(car.cars_number)
car1 = car("ben2", "250000")
car2 = car("pegou", "120")
print(car.cars_number)
car1.off()
car1.start()
car1.start()