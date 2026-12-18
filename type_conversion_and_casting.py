#TYPE CONVERSION AND TYPE CASTING
'''
TYPE CONVERSION --> implicit :- done by python complier
TYPE CASTING --> Explicit:- done by developer
'''
a=6
b=7.7
c=True
sum1=a+b
sum2=int(a+b) #type casting

print(type(a)) #type conversion -->gives int
print(type(b)) #type conversion -->gives float
print(type(c)) #type conversion -->gives bool
print(sum1,type(sum1)) #type conversion -->gives float
print(sum2,type(sum2)) #type casting result --> gives int