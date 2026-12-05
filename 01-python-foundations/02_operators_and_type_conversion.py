# PYTHON FOUNDATIONS — 02: OPERATORS AND TYPE CONVERSION
# Concepts:
# - Arithmetic operators perform calculations: +, -, *, /, %, and **.
# - Comparison operators return Boolean values: ==, !=, <, <=, >, >=.
# - Assignment operators update a variable, e.g. += and *=.
# - and, or, and not combine or invert Boolean conditions.
# - int(), float(), str(), and bool() convert values where conversion is valid.
# - Python's input() returns text (str), so convert numeric input before arithmetic.
# Learning note: Operator precedence determines evaluation order; parentheses make
# complicated expressions easier to read.

# OPERATORS, EXPRESSIONS, AND TYPE CONVERSION
# Original practice examples follow.

#arithmetic operators
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
#relational operators
print(a>b)
print(a>=b)
print(a<b)
print(a<=b)
print(a==b)
print(a!=b)
#assignment 
age=30
a=10
a+=2
print(a)
a-=1
print(a)
a*=10
print(a)
a/=10
print(a)
a*=2
print(a)
a%=3
print(a)
#logical operators
var=False
print(not(var))
print(not(5>8))
#and
print(5>3 and 3>2)
print(5>3 and 3>8)
print(5>8 and 3>2)
print(5>8 and 3>8)
#or
print(5>3 or 3>2)
print(5>3 or 3>8)
print(5>8 or 3>2)
print(5>8 and 3>8)
x=3
x+=5
print(x)
a=10
b=5
print(a/b)
print(5+10.0)
ans=6+10.0
print(type(ans))
ans1=6+10.0
ans2=int(6+10.0)
print(ans1, type(ans1))
print(ans2, type(ans2))
val=int("123")
print(type(val))
val=bool(10)
print(type(val), val)
val1=bool(-10)
print(type(val1), val1)
val=bool(0)
print(type(val),val)
a=input("enter a: ")
