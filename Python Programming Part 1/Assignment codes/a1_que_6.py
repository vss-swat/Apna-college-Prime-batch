#WAP to swap e numbers entered by the user

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
a=num1
b=num2

#now performing swapping
c=num1
num1=num2
num2=c

print("The original numbers are:",a,"and",b,",while the swapped numbers are:",num1,"and",num2,"!")