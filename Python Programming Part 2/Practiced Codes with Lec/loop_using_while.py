'''
# below is and example of infinite loop using while

while True:
    print("Hello World!")
'''
#---------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------
'''
# Q- To print string( say hello world), n number of times(say 5):
# FOR THIS WE USE THE COUNTER/ITERATOR VARIABLE!

count=1
while(count<=5):
    print("Hello World! ")
'''
   # if count>5:     # i wrote this part when i tried on my own, but it wasnt really needed
   #     break       # as in without this too the code runs correctly!
'''
    count  +=1
#-----------------
# Q- now similarly, for n=10

cnt=1
while(cnt<=10):
    print("Hello Python!",cnt)  # that cnt we wrote after the ,? it gives the number of count we are on now
    cnt +=1

print("After loop, count = ",cnt)  #11

'''
#-------------------------------------------------------------------------------
#----------------------------------------------------------------------------------
'''
# Q- To print numbers from 1 to 5

i=1 #iterator
while(i<=5):
    print(i)
    i +=1

'''
#-------------------------------------------------------------------------------
#----------------------------------------------------------------------------------
'''
# Q- To print numbers from 5 to 1

i=5 #iterator
while(i>=1):
    print(i)
    i -=1

'''
#-------------------------------------------------------------------------------
#----------------------------------------------------------------------------------
'''
# Q- To write a table of number N (say 6)

i=1 #iterator
while(i<=10):
    print(6*i)
    i +=1
#------------------------------
# if counter starting from zero?
cnt=0
while(cnt<10):
    print(6*(cnt+1))
    cnt +=1
#-----------------------------
# Q- now let us do it by taking input from using to write table of n

n=int(input("Enter the number:"))
j=1 #counter

while(j<=10):
    print(n*j)
   # print(f"{n}*{j}=",n*j) --> i did it correctly, just that we didnt study it in the course so far but did in the next parts lol!
    j +=1

'''