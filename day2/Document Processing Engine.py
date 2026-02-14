class Normalize:
    def __init__(self,text):
      self.text=text
    def normaly(self):
       return self.text.strip().lower()
      

    def letter(self):
       x={}
      
       for i in self.normaly():
          if i in x:
              x[i]+=1
          else:
               x[i]=1
       for key ,value in x.items():
          print(f"{key} : {value}")
    def word(self):
       y = {}

       for i in self.normaly().split(" "):
          if i in y:
             y[i]+=1
          else:
             y[i]=1
       for key, value in y.items():
           print(f"{key}---->{value}")
