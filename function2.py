# recognize lower and upper case 



def myfunc(name):
    ups=0
    low = 0 
    for item in name:
        if item.isupper():
            ups+=1
        elif item.islower():
            low+=1
        
    print(f"uper cas:{ups}")
    print(f"lower  case:{low}")

while True:
    name = input("please enter your name: ")
    if name.lower()=="exit":
        break
    myfunc(name)

