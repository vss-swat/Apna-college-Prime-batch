# break keyword:- eg we have to break or stop when we reach a multiple of 6

i=1

while(i<=10):
    if(i%6==0):
        break
    print(i)
    i+=1

print("Outside the loop now! ")

# continue statement := eg we have to skip the nos between 1 to 10 that are the multiple of 3

j=1

while(j<=10):
    if(j%3==0):
        #little key logic i missed when trying on my own:- j+=1
        j+=1
        continue
    print(j)
    j+=1

print("Continue eg done!")

# Question:- vPrint the odd numbers from 1 to 10(using break and continue keywords)
n=1

print("The odd numbers are: ")

while(n<=10):
    if(n%2==0):
        n+=1
        continue
    print(n)
    n+=1

# OR ANOTHER LOGIC FOR THE SAME QUESTION:=
m=1
print("Odd number using the another logic")
while(m<=10):
    print(m)
    m+=2