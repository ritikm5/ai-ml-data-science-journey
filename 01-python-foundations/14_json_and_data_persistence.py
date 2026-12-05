# PYTHON FOUNDATIONS — 14: JSON AND DATA PERSISTENCE
# Concepts:
# - JSON is a text format commonly used to exchange structured data.
# - json.loads(text) parses a JSON string into a Python object.
# - json.dumps(object) converts a Python object into a JSON string.
# - json.load(file) reads and parses JSON from a file.
# - json.dump(object, file) serializes a Python object directly to a file.
# - Python values map to JSON values (for example, True -> true and None -> null).
# - indent and sort_keys make JSON output easier to inspect.
# Learning note: JSON is not append-friendly in the same way as a plain text log.
# Appending a second JSON document to an existing JSON file usually makes the file
# invalid as one JSON document. Load, update, and rewrite the complete structure.

# JSON: SERIALIZATION, DESERIALIZATION, AND PERSISTING DATA
# Original practice examples follow.

json_string='{ "name":"shubham","isBusiness":true}'
print(type(json_string))
py_obj=json.loads(json_string)
print(type(py_obj))
print(py_obj)
import json
json_string='{"name":"shubham", "emotions":null}'
print(type(json_string))
py_obj=json.loads(json_string)
print(type(py_obj))
print(py_obj)
import json
py_obj={
    "name":"shubham",
    "emotions":None,
    "success":True
}
json_str=json.dumps(py_obj)
print(type(json_str))
print(json_str)
import json
with open("data.json","r") as f:
    py_obj=json.load(f)
    print(type(py_obj))
    print(py_obj)
import json
d={
    "name":"shubham",
    "business":True,
    "Country":"USA"
}
with open("data.json", "w") as f:
    json.dump(d,f, indent=4,sort_keys=True)
count=1
with open("names.txt","w") as f:
    while count<=5:
        user=input("enter name: ")
        f.write(user)
        f.write("\n")
        count+=1
with open("names.txt","r") as f:
    data=f.read()
    print(data)
with open("log.txt","a") as f:
    f.write("Program run successfully.")
with open("log.txt","r") as f:
    data=f.read()
    print(data)
num=1
list=[]
i=5
while num<=5:
    list.append(num*i)
    num+=1
print(list)
list=[5,10,15,20,25]
lists=[num for num in list if num>15]
print(lists)
import json
d={
    "mumbai":10,
    "singapore":8,
    "usa":100 
}
with open("cities.json","x") as f:
    js=json.dump(d,f)
import json
with open("cities.json","r") as f:
    py_obj=json.load(f)
    print(py_obj)
city=input("enter new city: ")
population=int(input("enter its population: "))
with open("cities.json","a") as f:
    d[city]=population
    js=json.dump( d,f) 
try:
    with open("data.txt","r") as f:
        print(f.read())
except FileNotFoundError:
    print("file doesnot found")
else:
    print("file exists")
finally:
    print("end of the program")
