# stored_password=12345

# entered_password= int(input("enter your password: "))


# while entered_password!=stored_password:
#     entered_password=int(input("enter your password again please: "))

# print(" your logged was successfull")555
# ___________________________________________________________________________

users = {
"amir":1234,
"reza":6547,
"farid":6789
}

entered_username= str (input("entered your name: "))
entered_password=int( input("entered your password: "))

while entered_username not in users or   users[entered_username]!=entered_password :

    print("❌your information was not my list of users")
    print("🔁enter your right information again: ")
    entered_username= str (input("entered your name: "))
    entered_password=int( input("entered your password: "))


print("login successful ✅")