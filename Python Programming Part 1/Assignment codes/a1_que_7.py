'''Q7-Ask the user for a temperature in Celsius (string input). Convert it to float,
then calculate and print temperature in Fahrenheit.
Conversion formula:
FahrenheitTemp = (CelsiusTemp ∗ (9/5)) + 32
'''

a=input("Enter the temp in degree celsius: ")
cel=float(a)

far=(cel * (9/5)+ 32)

print("The conversion of",cel,"degree celsius is:",far,"degree farenheit.")