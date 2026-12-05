# PYTHON FOUNDATIONS — 06: FUNCTIONS AND PROBLEM SOLVING
# Concepts:
# - def defines a reusable function; calling it executes its body.
# - Parameters receive input values; return sends a result back to the caller.
# - Default parameters provide a value when an argument is omitted.
# - lambda creates a small anonymous function (usually for short expressions).
# - Decomposition means breaking a larger problem into smaller functions.
# - Practice problems include factorials, digit operations, prime checking,
#   calculators, number properties, and simple guessing logic.
# Learning note: Prefer descriptive function names and avoid naming variables after
# built-ins such as sum, list, or str, because that shadows the built-in name.
# The original examples are retained as learning exercises; review edge cases such
# as negative input, zero, equal values, and division by zero.

# FUNCTIONS, PARAMETERS, RETURN VALUES, LAMBDA, AND PRACTICE PROBLEMS
# Original practice examples follow.

    print("hello")
    print("from python")
hello()
hello()
a=int(input("enter a: "))
b=int(input("enter b: "))
def sum(a,b):
    sum=a+b
    return sum
sum=sum(a,b)
print("Sum is",sum)
a=int(input("enter a: "))
b=int(input("enter b: "))
c=int(input("enter c: "))
def average(a,b,c):
    average=(a+b+c)/3
    return average
print("Average:",average(a,b,c))
def sum(a,b=1):
    return a+b
a=int(input("enter a: "))
b=int(input("enter b: "))
print("sum:",sum(a,b))
print("sum:",sum(a))
sum=lambda a,b:a+b
print(sum(2,4))
average=lambda a,b,c:(a+b+c)/3
print("Average: ",average(10,20,30))
n=int(input("enter n: "))
fact=1
i=1
while i<=n:
    fact=fact*i
    i+=1
print("Fact: ",fact)
fact=1
n=int(input("enter n: "))
for i in range(1,n+1):
    fact=fact*i
print(fact)   
n=int(input("enter n: "))
def calc_fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
        i+=1
    print(fact)
calc_fact(n)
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
n=int(input("enter n:"))
i=1
while i<=10:
    print(n,"x",i,"=",n*i)
    i+=1
i=1
while i<=10:
    if i%2==0:
        i+=1
        continue
    print(i)
    i+=1
word="adventure"
count=0
for var in word:
    if var in["a","e","i","o","u"]:
        count+=1
print("No of vowels:",count)
n=int(input("enter n: "))
sum=0
for num in range(1,n+1):
    sum=sum+num
print("Sum:",sum)
n=int(input("enter n: "))
def fact(n):
    fact=1
    for val in range(1,n+1):
        fact=fact*val
    return fact
print(fact(n))
a=int(input("enter a: "))
b=int(input("enter b: "))
c=int(input("enter c: "))
def largest(a,b,c):
    if a>b and b>c:
        return a
    elif b>a and b>c:
        return b
    elif c>a and c>b:
        return c
print("Largest num is",largest(a,b,c))
salary=int(input("enter n: "))
if salary>0 and salary<30000:
    final_tax_rate=salary*0.05
elif salary>=30000 and salary<=70000:
    final_tax_rate=salary*0.15
elif salary>70000:
    final_tax_rate=0.25*salary
else:
    print("Wrong input for salary")
print("Final tax rate is:",final_tax_rate)   
def func(a,b):
    for num in range(a,b+1):
        if num%2==0:
            print(num)
a=int(input("enter a: "))
b=int(input("enter b: "))
func(a,b)
def func(n):
    while n!=0:
        num=n%10
        print(num)
        n=n//10
n=int(input("enter n: "))
func(n)
def count(n):
    count=0
    while n!=0:
        count+=1
        n=n//10
    return count
n=int(input("enter n:"))
print("count:",count(n))
def sum(n):
    sum=0
    while n!=0:
        num=n%10
        sum=sum+num
        n=n//10
    return sum
n=int(input("enter n: "))
print("Sum of digits:",sum(n))
for num in range(1,101):
    if num%3==0 and num%5==0:
        print(num)
while True:
    n=input("enter n: ")
    try:
        if int(n)>0:
            print(n,"is positive")
        elif int(n)<0:
            print(n,"is negative")
    except:
        if n=="Quit":
            break
a=int(input("enter a: "))
b=int(input("enter b: "))
operation=input("enter operation: ")
def calculator(a,b,operation):
    if operation=="+":
        return a+b
    elif operation=="-":
        return a-b
    elif operation=="*":
        return a*b
    elif operation=="/":
        return a/b
print(calculator(a,b,operation))
count=0
n=int(input("enter n: "))
while True:
    for num in range(2,n-1):
        if n%num==0:
            count+=1
            break
        else:
            count=0
    if n==0:
        print("Not a prime number")
        break
    if n==1:
        print("Not a prime number")
        break
    if n==2:
        print("Smallest prime number")
        break
    elif count>0:
        print("False")
        break
    elif count==0:
        print("True")
        break
user=int(input("enter user: "))
guess=int(input("enter guess: "))
if guess==user:
    print("Correct!")
elif guess>=user:
    print("Too high")
elif guess<=user:
    print("Too low")
word="python"
