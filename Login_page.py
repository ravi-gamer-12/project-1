gmail=input("Enter ur gmail - ")
password=input("Enter ur password - ")
print("")
if gmail=='ravi@gmail.com' and password=="1234":
    print("WELCOME")
if password!="1234":
    print("INCORRECT PASSWORD-3 ATTEMPTS LEFT")
for i in range(1,4,1):
    pass_1=input("Enter ur password - ")
    if pass_1=="1234" and i==1:
        print("")
        print("WELCOME")
    elif pass_1!="1234" and i==1:
        print("")
        print("INCORRECT, 2 attempts left")
    elif pass_1=="1234" and i==2:
        print("")
        print("WELCOME")
    elif pass_1!="1234" and i==2:
        print("")
        print("INCORRECT, 1 attempts left")
    elif pass_1=="1234" and i==3:
        print("")
        print("WELCOME")
    elif pass_1!="1234" and i==3:
        print("")
        print("LOGIN FAILED")