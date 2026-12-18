'''
Q5-.Evaluate and print the result of the following expression:
x =10+3*2**2
Based on what you learnt in the lecture explain why the output is what it is.
'''

x=10+3*2*2

print(int(x))

'''
EXPLANATION:-
by the operator precedence rules,
we first perfrom multiplication(*) as per the priority order, so 3*2*2=6*2=12
then remains and comes addition(+) , the 10+12=22
thus we get the output as 22!
'''