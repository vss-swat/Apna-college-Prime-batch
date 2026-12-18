username=input("Enter username: ")
password=input("Enter password: ")

if (username=="abc" and password=="123"):
    print("Success!")
else:
    if(username!="abc"):
        print("Incorrect username!")
    else:
        print("Incorrect password!")