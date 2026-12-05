# PYTHON FOUNDATIONS — 09: COLLECTION PRACTICE
# Concepts practiced:
# - Iterating through lists of tuples and unpacking each tuple into variables.
# - Using sets to collect unique values and dictionaries to group related data.
# - Filtering values, calculating averages, sorting combined lists, and checking
#   for duplicates or common elements.
# - Building small menu-driven programs with dictionaries and user input.
# Learning note: These exercises are intended to develop problem-solving skills.
# Try tracing the data structure after every append(), add(), or dictionary update.
# Review empty collections, missing keys, duplicate values, and invalid input.

# COLLECTION PRACTICE AND PROBLEM SOLVING
# Original practice examples follow.

    ("alice","english"),
    ("bob","science"),
    ("charlie", "maths"),
    ("alice","maths"),
    ("charlie","science"),
    ("bob", "english"),
    ("bob","maths")
]
for val in info:
    print(val)
for name,subject in info:
    print(name)
    print(subject)
for name,subject in info:
    print(subject)
s=set()
for name,subject in info:
    s.add(subject)
print(s)
print(list(s))
list=[]
for name,subject in info:
    if subject=="english":
        list.append(name)
print(list)
info=[
    ("alice","english"),
    ("bob","science"),
    ("charlie", "maths"),
    ("alice","maths"),
    ("charlie","science"),
    ("bob", "english"),
    ("bob","maths")
]
dict={}
for name,subject in info:
    if dict.get(name)==None:
       dict.update({name:set()})
       dict[name].add(subject)
    else:
        dict[name].add(subject)
print(dict)
user=input("enter ur word: ")
if user[::]==user[::-1]:
    print(user,"is a palindrome")
else:
    print(user,"is not a palindrome")
list=[1,2,3,4,5,6,7]
sum=0
count=0
for num in list:
    sum=sum+num
    count+=1
average=sum/count
print("Average:",average)
list1=[]
while True:
    user=input("enter num: ")
    try:
        if user:
            list1.append(int(user))
    except:
        if user=="quit":
            break
print(list1)
list2=[]
while True:
    user=input("enter num: ")
    try:
        if user:
            list2.append(int(user))
    except:
        if user=="quit":
            break
print(list2)
list=list1+list2
list.sort()
print("Resukt: ",list)
tup=(1,2,3,4,5,6,7,8,9,10)
s_even=set()
s_odd=set()
print(type(tup))
for var in tup:
    if var%2==0:
        s_even.add(var)
    else:
        s_odd.add(var)
even_tuple=tuple(s_even)
odd_tuple=tuple(s_odd)
print("even:",even_tuple)
print("odd:",odd_tuple)
dict={}
while True:
    user=input("enter which operation to perform: ")
    if user=="A":
        name=input("enter name: ")
        marks=int(input("enter marks: "))
        if dict.get(name)==None:
            dict.update({
                  name:set()
                })
            dict[name].add(marks)
            print(dict)
    elif user=="B":
        name=input("enter whose marks to update: ")
        marks=int(input("enter marks: "))
        dict[name]=marks
        print(dict)
    elif user=="C":
        user=input("enter whom u want to search: ")
        if dict.get(user)!=None:
            print(dict[user])
    elif user=="D":
        print(dict)
words = ["apple", "banana", "kiwi", "cherry", "mango"]
dict={}
for val in words:
    if dict.get(val)==None:
        dict.update({
            val:len(val)
        })
print(dict)
user=input("enter string: ")
count=0
for val in user:
    if val==" ":
        count+=1
print("No of spaces in the string:",count)
list1=[1,2,4,5,6]
list2=[7,8,10,12,15]
for val in list[1]:
    if val in list[2]:
        print("common element")
    else:
        print("no common element")
set1={1,2,3,4,5}
set2={6,7,8,9,10}
if set1.intersection(set2)==None:
    print("common elements are there")
else:
    print("no common elements")
list=[1,22,2,2,3,4,5,6,6,7]
s=set(list)
print(s)
for val in s:
    if list.count(val)>1:
        print(val)
count=0
user=input("enter string: ")
s=set(user)
for char in s:
    print(char)
    count+=1
print(count)
class Student:
