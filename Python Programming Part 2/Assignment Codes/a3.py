'''
Q3. Write a function that prints the digits of a number, n .
For eg: n = 312 , there are 3 digits in it 3, 1 and 2 & we need to print them.
[Hint - The right most digit of a number N is N%10.
And to remove the right most digit from a number, we can do N = N / 10.]
'''

def digit():
    n=int(input("Enter your number: "))
    i=10
    while( i in n):
        i= 10
        n=n%10
        print(n)

        i *= 10
        
        # print (n)
        # print (int(n))

    return n

digit()