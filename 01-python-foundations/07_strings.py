# PYTHON FOUNDATIONS — 07: STRINGS
# Concepts:
# - A string (str) is an immutable sequence of characters.
# - len(text) returns the number of characters.
# - Indexing accesses one character; positive indexes start at 0 and negative
#   indexes count backward from the end.
# - Slicing text[start:stop:step] extracts a portion; stop is excluded.
# - format() and f-strings insert values into readable text.
# Learning note: Strings are immutable: operations create new strings rather than
# changing individual characters in place.

# STRINGS: LENGTH, INDEXING, SLICING, AND FORMATTING
# Original practice examples follow.

print(len(word))
word1="i love"
word2="python"
print(word1+ " "+word2)
print(word[2])
word="python"
print(word[2])
for var in word:
    print(var)
str="python"
print(str[2:4])
str="i study from apna college"
print(str[13:25])
print(str[13:])
print(str[:])
print(str[13:len(str)])
print(str[:len(str)])
print(str[-4:-2])
a=5
b=10
sum=a+b
print("sum is {}".format(sum))
print("language is {}".format("python"))
print("sum of {} and {} is {}".format(a,b,sum))
print("sum of {0} and {1} is {2}".format(a,b,sum))
print("sum of {a} and {b}".format(a=1,b=2))
a=5
b=10
print(f"sum of a and b is {a+b}")
print(f"average of a and b is {(a+b)/2}")
marks1=99
marks=89
marks3=100
marks4=65
marks5=90
marks=[89,99,100,82,87,"abc", 99.8]
