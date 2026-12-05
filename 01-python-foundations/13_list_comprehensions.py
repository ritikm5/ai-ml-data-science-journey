# PYTHON FOUNDATIONS — 13: LIST COMPREHENSIONS
# Concepts:
# - A list comprehension builds a list from an iterable in a concise expression.
# - The general shape is [expression for item in iterable].
# - Add an if condition to filter items.
# - Conditional expressions can transform values, e.g. replace negative values.
# Learning note: Use a regular for-loop when the comprehension becomes difficult
# to understand; readability is more important than writing the shortest line.

# LIST COMPREHENSIONS
# Original practice examples follow.

for i in range(6):
    squares.append(i*i)
print(squares)
list=[i*i for i in range(6)]
print(list)
list=[i*i for i in range(6) if i%2!=0]
print(list)
list=[-2,-4,3,5,2,-1]
list2=[0 if x<0 else x for x in list]
print(list2)
words=["hello","python","apnacollege"]  
print(words[0].upper())
words=[val.upper() for val in words]
print(words)
import json
