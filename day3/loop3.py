# شمارش تعداد حروف

x = input("please enter your name: ")
x = x.lower()
x = x.replace(" ","")
name ={}
for i in x:

    # if i==" ":
    #     continue
     
    if i in name:
        name [i]+=1
    
    else:
         name[i]=1
      
      
      
for key, value in name.items():
    print(f"{key} : {value}")
