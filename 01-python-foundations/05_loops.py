# PYTHON FOUNDATIONS — 05: LOOPS
# Concepts:
# - while repeats while its condition remains True.
# - for iterates over items in an iterable such as a string or range.
# - range(stop), range(start, stop), and range(start, stop, step) generate integer
#   sequences; the stop value is excluded.
# - break exits the nearest loop; continue skips to its next iteration.
# - Counters and accumulators track progress and running totals.
# Learning note: Make sure while-loop state changes so the loop can eventually stop.
# An incorrectly placed increment can cause an infinite loop or skip values.

# LOOPS: WHILE, FOR, RANGE, BREAK, AND CONTINUE
# Original practice examples follow.

print("hello world")
print("hello world")
print("hello world")
print("hello world")
count=1
while count<=5:
    print("hello world",count)
    count+=1
count=1
while count<=10:
    print("hello world",count)
    count+=1
print("after loop count is",count)
i=5
while i>=1:
    print("hello world",i)
    i-=1
print("after loop count is",i)
i=0
while i<5:
    print("hello world",i)
    i+=1
n=int(input("enter n: "))
i=1
while i<=10:
    print(n,"x",i,"=",n*i)
    i+=1
n=int(input("enter n: "))
i=0
while i<10:
    print(n,"x",i+1,"=",n*(i+1))
    i+=1
i=1
while i<=10:
    if i%6==0:
        break
    print(i)
    i+=1
print("outside loop")
i=1
while i<=10:
    if i%3==0:
        i+=1
        continue
    print(i)
    i+=1
print("outside loop")
i=1
while i<=10:
    if i%2==0:
        i+=1
        continue
    print(i)
    i+=1
i=1
while i<=10:
    print(i)
    i+=2
i=0
while i<10:
    i+=1
    if i%2==0:
        continue
    print(i)
string="hello"
for var in string:
    print(var)
string="hello"
if "o" in string:
    print("o exists in string")
for i in range(5):
    print(i)
for i in range(5):
    print(i+1)
for i in range(5):
    print("hello world")
word="artificial intelligence"
ans=0
for var in word:
    if var=="i":
        ans+=1
print("No of i:",ans)
word="artificial"
count=0
for var in word:
    if var=="i" or var=="a" or var=="e" or var=="o" or var=="u":
        count+=1
print("No of vowels:",count)        
word="artificial"
count=0
for var in word:
    if var in["a","e","i","o","u"]:
        count+=1
print("No of vowels:",count)
for i in range(5):
    print(i)
for i in range(1,6):
    print(i)
for i in range(1,10,2):
    print(i)
for i in range(2,11,2):
    print(i)
n=int(input("enter n: "))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("sum of",n,"numbers:",sum)
sum=0
for i in range(1,6):
    sum=sum+i
print(sum)
def hello():
