# PYTHON FOUNDATIONS — 08: COLLECTIONS
# Concepts:
# - list: ordered, mutable sequence; supports indexing, append(), insert(), and sort().
# - tuple: ordered, immutable sequence; a one-item tuple needs a trailing comma.
# - dict: key-value mapping; keys are used to look up associated values.
# - set: collection of unique elements; useful for membership and set operations.
# - Common operations include iteration, slicing, keys(), values(), items(),
#   get(), update(), add(), remove(), union(), and intersection().
# Learning note: Avoid using names such as list, dict, set, and sum for variables;
# those names hide Python's built-in functions/types.

# CORE COLLECTIONS: LISTS, TUPLES, DICTIONARIES, AND SETS
# Original practice examples follow.

print(marks)
print(len(marks))
print(marks[1])
print(marks[4])
marks[2]=70
print(marks)
print(type(marks))
print(marks[1:3])
print(marks[0:5])
print(marks[:len(marks)])
print(marks[-4:-2])
list=[]
list.append(10)
print(list)
list.append(20)
print(list)
nums=[1,2,3]
nums.append(4)
print(nums)
nums.insert(1,5)
print(nums)
nums.insert(2,10)
print(nums)
nums.sort()
print(nums)
nums.sort(reverse=True)
print(nums)
nums.reverse()
print(nums)
nums=[1,2,3,4,5]
for val in nums:
    print(val)
list=[1,2,3,10,4]
count=0
for val in list:
    if val!=10:
        count+=1
    elif val==10:
        print(count)
        break
nums=[1,2,3,10,4]
x=10
idx=0
for val in nums:
    if val==x:
        print("x found at:",idx)
        break
    idx+=1
tup=(1,2,3,4,5,"abc", 1.54)
print(tup, len(tup), type(tup))
print(tup[2])
list=[1,2,3,4,5]
lists=[1]
tup=(1,)
print(type(tup))
print(tup[0:3])
tup=(1,2,3,4,5,"abc", 1.54)
print(tup[:])
tup=(1,2,3,4,5)
for num in tup:
    print(num)
sum=0
for num in tup:
    sum=sum+num
print(f"Sum is {sum}")
tup=(2,3,2,2,3,5,7)
print(tup.index(2))
print(tup.index(3))
print(tup.count(2))
dict={
    "name":"shradha",
    "age":30,
    "subj":["marths","science"]
}
info={
"name":"shubham",
"cgpa":9,
"subject":["maths", "science"],
3.14:"pi"
}
print(info)
print(type(info))
print(info["name"])
print(info[3.14])
dict["cgpa"]=9.9
print(dict["cgpa"])
print(info.keys())
print(info.values())
print(info.items())
dict_keys=list(info.keys())
print(dict_keys)
print(type(dict_keys))
dic_values=list(info.values())
print(dic_values)
print(list[info.items()])
dict={
    "name":"shubham",
    "age":29
}
print(dict.get("age2"))
print("end")
dict.update({
"city":"delhi"
})
print(dict)
set={1,2,3,4}
print(type(set))
set={1,2,3,4,4,4,4}
print(set)
print(len(set))
set.add(5)
print(set)
s=set()
print(s)
print(type(s))
s.add(2)
print(s)
s.add(3)
s.add(5)
s.add(7)
print(s)
s.remove(5)
print(s)
s.clear()
print(s)
s={1,2,3,4,5}
s.remove(1)
print(s)
s.pop()
print(s)
s1={5,6,7,8}
print(s.union(s1))
print(s.intersection(s1))
info=[
