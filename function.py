# creat password

def PassValidation(password):
 if len(password)<8:
    print("your password must be at least 8length")
    return False
 elif password.isnumeric():
    print("your pasword must have at least one letter")
    return False
 elif password.isalpha():
     print("your password must have at least one number")
     return False
 else:
    print("yor pasweord has true")
    return True


while True:
    password = input("please enter your password: ")
    if PassValidation(password):
       break