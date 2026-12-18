# print sum of n natural numbers,  say n=5 for now so it will be 1+2+3+4+5

n=int(input("Enter value of n :-"))

sum=0

for i in range(1,n+1):  
    sum +=i 

print(sum)