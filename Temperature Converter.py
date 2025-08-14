import math
def  convert_temperature():
    a,b=input("Enter temperature along with Celsius(C)/Fahrenheit(F) separated by space: ").split()
    a= float(a)
    if b.upper() == 'C':
        converted_temp = (a * 9/5) + 32
        round(converted_temp, 2)
        print(f"{a}°C is {converted_temp:.2f}°F")  
    elif b.upper() == 'F':
        converted_temp = (a - 32) * 5/9
        round(converted_temp, 2)
        print(f"{a}°F is {converted_temp:.2f}°C")
    else:
        print("Invalid input. Please enter temperature followed by 'C' or 'F'.")
convert_temperature()
