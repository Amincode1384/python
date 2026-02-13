# list of book 
class Book:
    def __init__(self,title):
      self.title = title
      self.books = {}
    def addbook (self):
       number = int(input("teadad ketab ra vared kon: "))
       for i in range(number):
          name= input("name ketabha ra vared kon: ")
          year= input("sal chap ra vared kon: ")
          self.books[name]=year

    def read(self):
       for x,y in self.books.items():
          print(f"{x} --> {y}")


    def remove(self):
     name = input("name ketab ra vared kon:")
     if name not in self.books:
          print("this book nat in this list.")
     else:
         self.books.pop(name)

    def search(self):
       name = input("name ketab ra vared kon:")
       if name not in self.books:
          print("this book nat in this list.")
       else:
         print(f"{name}  --> {self.books[name]}")

    def mortabet(self):
      year = input("sal ra vared kon: ")

      found =False
      for x,y in self.books.items():
         if y==year:
             print(x)
             found= True
      if not found:
            print("hich ketabi ba in sal peyda nashod ❌")


title1 =Book("oloom ensani ")
title1.addbook()
title1.mortabet()
