# write a function to calculate the factorial of n
# GOOD LOGIC BASED QUE

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i  # that is fact *= i

    return fact

print(factorial(5))
    