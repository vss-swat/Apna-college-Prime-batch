'''
Q10- Take a decimal number as input (like 45.78 ) and output its:
• integer part - 45
• fractional part - .78
'''

a=input("Enter the decimal number: ")

f=float(a)
i=int(f)
f=float(a)-i

print("The decimal number",a,"\nin integer part is:",i,"\nand that for fraction part is:",f)