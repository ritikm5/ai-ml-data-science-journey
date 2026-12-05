# PYTHON FOUNDATIONS — 04: CONDITIONALS
# Concepts:
# - if runs a block when its condition is True.
# - elif checks another condition when earlier conditions were False.
# - else handles the remaining cases.
# - and/or combine conditions; comparison expressions produce Boolean values.
# - match/case (Python 3.10+) compares a value against a set of patterns.
# - Indentation defines the body of each conditional block.
# Learning note: Arrange ranges carefully so boundary values are handled exactly once.
# The login examples are demonstrations only; never hard-code real passwords.

# CONDITIONAL LOGIC: IF, ELIF, ELSE, AND MATCH
# Original practice examples follow.

if age>=18:
    print("you can vote")
age=15
if age>=18:
    print("you can vote")
age=21
if age>=18:
    print("you can vote")
    print("you can drive")
age=21
if age>=18:
    print("you can vote")
    print("you can drive")
else:
    print("you can't vote")
age=15
if age>=18:
    print("you can vote")
    print("you can drive")
else:
    print("you can't vote")
age=int(input("enter age: "))
if age>=18:
    print("you can vote")
    print("you can drive")
else:
    print("you can't vote")
    print("you can't drive")
color=input("enter color: ")
if color=="red":
    print("stop")
elif color=="green":
    print("go")
elif color=="yellow":
    print("look")    
else:
    print("wrong color")
age=int(input("enter age: "))
if age>0 and age<13:
    print("child")
elif age>=13 and age<=18:
    print("teenager")
elif age>18 and age<120:
    print("adult")
else:
    print("wrong input for age")
username=input("enter username: ")
password=input("enter password: ")
if username=="admin" and password=="pass":
    print("Logged in successfully!")
elif username!="admin" and password!="pass":
    print("wrong credentials!!")
elif username!="admin" and password=="pass":
    print("wrong username")
elif username=="admin" and password!="pass":
    print("wrong password")
n=int(input("enter n: "))
if n%5==0:
    print(n,"is a multiple of 5")
else:
    print(n,"is not a multiple of 5")
n=int(input("enter n: "))
if n%2==0:
    print(n,"is even")
else:
    print(n,"is odd")
username=input("enter username: ")
password=input("enter password: ")
if username=="admin" and password=="pass":
    print("successfully logged in!")
else:
    if username!="admin" and password!="pass":
        print("wrong credentials")
    elif username!="admin" and password=="pass":
        print("wrong username")
    elif username=="admin" and password!="pass":
        print("wrong password")
color=input("enter color: ")
match color:
    case "red":
        print("stop")
    case "yellow":
        print("look")
    case "green":
        print("go")
    case _:
        print("wrong input for traffic light color")
print("hello world")
