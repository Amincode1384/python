
class todolist:
    def __init__(self,task):
      self.tasks = task
 
      
    def addtask(self):
     enter_name=input("please add your task:")
     return self.tasks.append(enter_name)
    def removetask(self):
       remove_name=input("please remove your task:")
       if remove_name not in self.tasks:
          print("your name was not in list🙂")
       else:
          self.tasks.remove(remove_name)
    def search(self):
       search=input("pleas enter your populer word: ")
       found=False
       for task in self.tasks:
          if search.lower()  in task.lower():
             
              print(task)
              found=True
          if not found:
               print("your name was not in list🙂")
              

    def name(self):
     print(self.tasks)

    
       
     