import 
        
count= int(input("pleas enter your number of task:  "))
x=0

list_todo=[]
while x<count:
    name= input("please enter name of tasks:")
    list_todo.append(name)
    x+=1

names=todolist(list_todo)
names.search()