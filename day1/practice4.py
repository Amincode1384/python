# information of scors student
class Student:
 def __init__(self, name):
      self.name = name
      self.score = {}
     

 def miangin(self):
    if not self.score:
       return 0
    else:
        total =sum(self.score.values())
        average= total/len(self.score)
        return average

 def ghabool(self):
      if self.miangin()<10:
       print("This student has not been accepted this semester. ")
      else:
       print("This student has  been accepted this semester.")


 def get_scores(self):
    num_lesson = int(input("enter number of lessons:"))

    for i in range(num_lesson):
       cures=input("enter your courses:")
       score=int(input("enter score of lessons:"))
       self.score[cures]= score



          

student1 = Student("ali")
student1.get_scores()
print(student1.miangin())
student1.ghabool()
