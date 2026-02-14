
x="Python is great and Python is fun"
x=x.lower()
x=x.strip()
name={}
word={}
for i in x:
    if i==" ":
        continue
    elif i in name:
        name[i]+=1
    else:
        name[i]=1

for key , value in name.items():
    print(f"{key} -->{value}")
y=x.split(" ")
for i in y:
    if i in word:
     word[i]+=1
    else:
        word[i]=1

for key , value in word.items():
    print(f"{key} ---->{value}")