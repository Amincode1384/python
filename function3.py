# recognise odd or even 

number=[]
a=0

def regonise(number):
 for n in number:
      if n % 2==0:
          print(f" number:{n} is even ")
      else:
         print(f" number:{n} is odd")


while a<5:
   numbering = int(input("please enter your number: "))
   number.append(numbering)
   a+=1 


regonise(number)