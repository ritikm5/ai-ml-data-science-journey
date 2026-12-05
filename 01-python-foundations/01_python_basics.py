# PYTHON FOUNDATIONS — 01: BASICS
# Concepts:
# - print() displays information in the terminal.
# - Variables are names that refer to values; Python determines a value's type at runtime.
# - Common built-in types introduced here: str, int, float, bool, and NoneType.
# - type(value) helps inspect the type of a value.
# - Comments explain code to readers; Python ignores single-line comments.
# Learning note: These are small practice snippets. Run them individually or in sequence
# while learning, because later examples may reuse variable names.

# PYTHON BASICS: PRINTING, VARIABLES, DATA TYPES, AND COMMENTS
# Original practice examples follow.

print("hello world")
print("apna college")
print("hello world")
print("with python")
print("hello world", "with python")
print("hello \nworld", "with python")
name="shradha"
age=35
pi=3.14
print(name,age,pi)
print("my name is",name)
print("my age is",age-5)
_name="shradha"
_age=20
_pi=3.15
print(_name, _age, _pi)
print(type(age))
print(type(pi))
print(type(name))
isPrime=True
print(type(isPrime))
isPrime=None
print(type(isPrime))
#single line comment
'''multi
line comment'''
a=10
b=20
sum=a+b
print("Sum of a and b:",sum)
a=10
b=5
