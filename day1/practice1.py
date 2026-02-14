# محیط و مساحت یک مربع



class Rectangle:
    def __init__(self, width, height):
      self.width = width
      self.height = height
    
    def erea(self):
       return self.width*self.height
    
    def perimeter(self):
       return (self.width + self.height)*2
    
y=int(input("pleas enter  width: "))
x=int(input("pleas enter  width: "))
z=Rectangle(x,y)
print(f"the erea is: {z.erea()}")    
print(f"the erea is: {z.perimeter()}")   