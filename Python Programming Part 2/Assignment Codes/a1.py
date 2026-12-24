''' Q1- Write a program that takes  salary as input. Using conditional statements,
calculate the final tax rate based on these rules:
• If salary < 30,000 → 5%
• If salary is 30,000–70,000 → 15%
• If salary > 70,000 → 25%
'''

def tax_rate():
    sal=int(input("Enter the amount of salary: "))
    if(sal >=0 and sal<30000):
        tax= sal* 0.05

    elif(sal>=30000 and sal<= 70000):
        tax = sal * 0.15

    elif(sal>70000):
        tax=sal*0.25
    
    else:
        print("Wrong salary.")

    return tax

print("The final tax rate of the given salary is: ",tax_rate())

