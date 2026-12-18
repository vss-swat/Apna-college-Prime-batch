'''
age=int(input("Enter your age: "))

if age>=18:
    print("You can vote!")
    print("You can drive!")
elif 16<=age<18:
    print("your application would go under scrutiney!")
else:
    print("Sorry, you cannot vote!")
'''

#---------------------------
'''
#Traffic light
colour=input("Enter the colour: ")

if colour=="red":
    print("stop!")
elif colour=="yellow":
    print("Look aorund")
elif colour=="green":
    print("Go!")
else:
    print("Wrong colour for traffic light.")
'''
#---------------------------------
'''
#<13-->child, 13-18-->teenager, 18> -->adult
age= int(input("Enter your age: "))

if age<13:
    print("You are a child!")
elif (age>13 and age <18):
    print("You are a teenager!")
else:
    print("You are an adult!")
'''
#-------------------------------
'''
#checking if the username and password are matching or not

u=input("Enter the username: ")
p=input("Enter the password: ")

if (u=="abc" and p=="Hit@908"):
    print("Access granted!")
elif (u!="abc"):
    print("Incorrect username!")
else:
    print("Incorrect password!")

'''
#------------------

#LECTURE 2


#'''
#to check if n is multiple of 5 or not

n=int(input("Enter your number:"))

if ((n%5)==0):
    print("Yes, number is multiple of 5!")
else:
    print("No, the number is not a multiple of 5!")

#'''