class user:
    def __init__(self, fname, lname):
      self.fname = fname
      self.lname = lname
    def fullname(self):
       print(f"my fullname is {self.fname}{self.lname}")


u1 = user("amir","amiri")
u1.fullname()
print(u1.fname)

class student(user):
   def__init__(self):
    
       