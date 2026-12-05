# PYTHON FOUNDATIONS — 11: FILE HANDLING
# Concepts:
# - open(path, mode) opens a file; common modes include r (read), w (overwrite),
#   a (append), and x (create only if it does not already exist).
# - read() reads file content; readline() reads one line; write() writes text.
# - with open(...) as file uses a context manager to close the file automatically.
# - os.remove() deletes a file; use it carefully because deletion may be irreversible.
# - File paths are resolved relative to the program's current working directory.
# Learning note: Prefer the with statement and specify encoding="utf-8" in
# cross-platform projects. The original examples are retained unchanged.

# FILE HANDLING: READING, WRITING, APPENDING, AND FILE MODES
# Original practice examples follow.

data=f.read()
print(data)
print(type(data))
f.close()
f=open("sample.txt","r")
data=f.readline()
print(data)
data=f.readline()
print(data)
data=f.readline()
print(data)
data=f.readline()
print(data)
print(type(data))
f.close()
f=open("sample.txt","w")
f.write("text to be overwritten")
f.close()
f=open("sample.txt")
print(f.read())
f.close()
f=open("sample.txt","a")
f.write("\nnew text being appended")
f.close()
f=open("sample2.txt","x")
f.write("new file creatyed using x mode.")
f.close()
f=open("sample.txt","r+")
f.write("this")
print(f.read())
f=open("sample.txt", "a+")
f.write("123")
print(f.read())
f.close()
f=open("sample.txt","w+")
f.write("shubham")
print(f.read())
f.close()
with open("sample.txt","r") as f:
    data=f.read()
    print(data)
    print(len(data))
    print(type(data))
import os
os.remove("sample.txt") 
count=1
with open("sample.txt","r") as f:
    while True:
        data=f.readline()
        if "python" in data:
            print("word found",count)
            break
        print(data)
        count+=1
try:
