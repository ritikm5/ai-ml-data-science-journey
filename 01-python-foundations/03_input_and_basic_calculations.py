# PYTHON FOUNDATIONS — 03: INPUT AND CALCULATIONS
# Concepts:
# - input() reads text entered by a user.
# - Convert input to int or float before doing numeric calculations.
# - Arithmetic expressions can model averages, temperature conversion, area,
#   simple interest, swapping values, and extracting integer/fractional parts.
# - round(value, digits) rounds a numeric result for display.
# Learning note: Real programs should validate input and handle invalid values
# (for example, text entered where a number is expected).

# USER INPUT AND BASIC CALCULATIONS
# Original practice examples follow.

print(a)
b=input("enter username: ")
print("welcome",b)
a=input("enter a: ")
b=input("enter b: ")
sum=a+b
print("Sum of a and b:",sum)
a=int(input("enter a: "))
b=int(input("enter b: "))
sum=a+b
print("Sum of a and b: ",sum)
a=float(input("enter a: "))
b=float(input("enter b: "))
sum=a+b
print("Sum of a and b: ",sum)
a=float(input("enter a: "))
b=float(input("enter b: "))
average= (a+b)/2
print("Average of a and b: ",average)
username=input("enter your username: ")
age=int(input("enter your age: "))
print("Hello",username,"you are",age,"years old!")
num1=float(input("enter num1: "))
num2=float(input("enter num2: "))
print("Sum of num1 and num2:",num1+num2)
print("Difference of num1 and num2:",num1-num2)
print("Product of num1 and num2:",num1*num2)
print("Quotient of num1 and num2:",num1/num2)
a=int(input("enter a: "))
b=int(input("enter b: "))
c=float(input("enter c: "))
a=float(a)
b=float(b)
average=(a+b+c)/3
print("Average of a,b and c: ",average)
user=input("enter a number: ")
user_int=int(user)
user_float=float(user)
user_str=str(user)
print(user_int, type(user_int))
print(user_float, type(user_float))
print(user_str, type(user_str))
x=10+3*2**2
print(x)
a=int(input("enter a: "))
b=int(input("enter b: "))
print("before swapping: ")
print("a:",a)
print("b:",b)
temp=a
a=b
b=temp
print("after swapping: ")
print("a:",a)
print("b:",b)
temp_celc=input("enter temp: ")
temp_celc=float(temp_celc)
temp_fah=(temp_celc*(9/5)+32)
print("Temperature in fahrenhiet:",temp_fah)
r=float(input("enter radius: "))
area=3.14*r*r
print("Area:",area)
p=input("enter p:")
r=input("enter r:")
t=input("enter t:")
p=float(p)
r=float(r)
t=float(t)
si=(p*r*t)/100
print("Simple interest:",si)
num=float(input("enter num:"))
print("Integer part:",int(num))
fract=num%1
print("Fractional part:",round(fract,2))
age=21
