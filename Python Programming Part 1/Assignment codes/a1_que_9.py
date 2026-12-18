'''
Q9-Ask the user for: Principal (P), Rate (R), Time (T). Convert all to float and
compute simple interest:
SI = (P ∗ R ∗ T)/100
'''

p=input("Enter Principle: ")
r=input("Enert Rate: ")
t=input("Enter Time: ")

p=float(p)
r=float(r)
t=float(t)

si=(p*r*t)/100

print("--------------")
print("The principle is:",p)
print("The rate is:",r)
print("The time is:",t)
print("The simple interest is :",si)