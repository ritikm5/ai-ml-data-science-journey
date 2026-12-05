# PYTHON FOUNDATIONS — 10: OBJECT-ORIENTED PROGRAMMING (OOP)
# Concepts:
# - A class defines a blueprint; an object is an instance of that class.
# - __init__ initializes each new object; self refers to the current instance.
# - Instance attributes belong to an object; class attributes are shared via the class.
# - Instance methods receive self; class methods receive cls; static methods receive
#   neither automatically.
# - Encapsulation groups data and behavior. A leading underscore is a convention;
#   double-leading underscores trigger name mangling, not absolute security.
# - Inheritance lets a class reuse/extend another class; super() delegates to a parent.
# - Multiple inheritance, abstract base classes, and method overriding are introduced.
# - Polymorphism lets different object types expose a common method interface.
# Learning note: These examples are exploratory. In production code, validate state,
# use clear method contracts, and consider Python's method resolution order (MRO).

# OBJECT-ORIENTED PROGRAMMING: CLASSES, OBJECTS, INHERITANCE, AND POLYMORPHISM
# Original practice examples follow.

    subject="python"
    college="ABC"
    year="4th year"
a=10
stu1=Student()
print(stu1)
stu2=Student()
print(stu2)
print(stu1.subject, stu1.college, stu1.year)
print(stu2.subject, stu2.college, stu2.year)
print(type(stu1))
l=[1,2]
print(type(l))
s=set()
print(type(s))
t=(1,23)
print(type(t))
class Student:
    subject="python"
    college="ABC"
    year="4th"
stu1=Student()
print(stu1)
stu2=Student()
print(stu2)
print(stu1.subject,stu1.college, stu1.year)
print(stu2.subject,stu2.college, stu2.year)
print(type(stu1))
l=[1,2]
s=set()
t=(1,2)
print(type(l))
print(type(s))
print(type(t))
class Student:
    subject="python"
stu1=Student()
print(stu1.subject)
class Student:
    def __init__(self,name,cgpa):
        print("constructor was called")     
        self.name=name 
        self.cgpa=cgpa
    def get_cgpa(self):
        return self.cgpa
stu1=Student("apporva",8.4)
stu2=Student("rahul",9.2)
stu3=Student("shradha",9)
print(stu1.name,stu1.cgpa, stu2.name,stu2.cgpa,stu3.name)
# print(stu1.get_cgpa())
class Student:
    college_name="ABC college"
    pi=3.1
    def __init__(self,name,gpa):
        self.name=name
        self.gpa=gpa
        self.pi=3.14
stu1=Student("Rahul", 9.2)
print(stu1.name, stu1.gpa, Student.college_name, stu1.college_name, stu1.pi, Student.pi)       
class Laptop:
    storage_type="ssd"
    def __init__(self,ram,storage):
        self.ram=ram
        self.storage=storage
    @classmethod
    def get_store(cls):
        print(cls.storage_type)
    def get_info(self):
        print(f"laptop has {self.ram} ram and {self.storage} {self.storage_type}")
    @staticmethod
    def discount(price, amount):
        discount=price-amount
        print(discount)
l1=Laptop("16gb", "512gb")
l2=Laptop("20gb", "256gb")   
l1.get_info() 
l1.get_store()
Laptop.get_store()
l1.discount(100,10)
class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
p1=Product("mobile", 100)
print(p1.name, p1.price)
class Product:
    count=0
    def __init__(self,name,price):
        self.name=name
        self.price=price
        Product.count+=1
p1=Product("mobile", 10000)
p2=Product("cell", 100)  
p3=Product("c",100)  
print(Product.count)
class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    @staticmethod
    def discounted(price,discount):
        discounted= price-discount
        print(discounted)
p1=Product("mob",100)
p1.discounted(100,10)
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
acc1=BankAccount("rahul", 1000000)
print(acc1.name, acc1.balance)
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self._balance=balance
acc1=BankAccount("shubham", 20000000000000000000)
print(acc1._balance)
class BankAccount:
    def __init__(self, name, balance):
        self.name=name
        self.__balance=balance
acc1=BankAccount("rahul", 1000000)
print(acc1._BankAccount__balance)
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def set_balance(self, newbalance):
        self.__balance=newbalance
        return self.__balance
acc1=BankAccount("rahil",100)
print(acc1.get_balance())  
print(acc1.set_balance(1000))
class Employee:
    start_time="10am"
    end_time="6pm"
class Teacher(Employee):
    def __init__(self,subject):
        self.subject=subject
t1=Teacher("maths")
print(t1.start_time, t1.end_time, t1.subject)
class Employee:
    start_time="10am"
    end_time="6pm"
    def change_time(self, newend):
        self.end_time=newend
class Teacher(Employee):
    def __init__(self,subject):
        self.subject=subject
class AdminStaff(Teacher):
    def __init__(self,role):
        self.role=role
t1=Teacher("Maths")
t1.change_time("9pm")
print(t1.subject, t1.start_time, t1.end_time)
staff1=AdminStaff("manager")
print(staff1.role, staff1.end_time, staff1.start_time)
class Employee:
    start_time="9am"
    end_time="6pm"
class Adminstaff(Employee):
    def __init__(self,role):
        self.role=role
class Accountant(Adminstaff):
    def __init__(self,salary,role):
        super().__init__(role)
        self.salary=salary
acc1=Accountant(25000000,"ca")
print(acc1.role, acc1.salary, acc1.start_time)
class Teacher:
    def __init__(self,salary):
        self.salary=salary
class Student:
    def __init__(self,gpa):
        self.gpa=gpa
class TA(Teacher,Student):
    def __init__(self,salary,gpa,name):
        super().__init__(salary)
        Student.__init__(self,gpa)
        self.name=name
ta1=TA(150000, 9.3, "shradfha")
print(ta1.name, ta1.salary, ta1.gpa)
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def make_sound():
        pass
class Lion(Animal):
    def make_sound(self):
        print("roar")
class Cow(Animal):
    def make_sound(self):
        print("MOO!")
l=Lion()
l.make_sound()
c=Cow()
c.make_sound()
class Employee:
    def get_designation(self):
        print("Employee")
class Teacher(Employee):
    def get_designation(self):
        print("Teacher")
t1=Teacher()
t1.get_designation()
class Teacher():
    def get_designation(self):
        print("Teacher")
class Accountant():
    def get_designation(self):
        print("Accountant")
t1=Teacher()
t1.get_designation()
a1=Accountant()
a1.get_designation()
class BankAccount:
    def __init__(self, account_number, owner_name, balance):
        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
    def deposit(self, deposit):
        return self.deposit
    def withdraw(self, withdraw):
        return self.withdraw
    def check_balance(self,deposit,withdraw):
        check_balance= self.balance+deposit-withdraw
        return check_balance
b1=BankAccount(101, "shubham", 10000000000)
print(b1.check_balance(20000000, 200))
class Book:
    list_r=[]
    count=0
    def __init__(self, title, author, list):
        self.title=title
        self.author=author
        self.list= Book.list_r.append(list)
        Book.count+=1
    def newreview(self,list):
        self.list=Book.list_r.append(list)
        Book.count+=1
    def countreview(self):
        return Book.count
b1=Book("AB", "ABC","A")
print(b1.title,b1.author, b1.list_r )
b1.newreview("good")
print(Book.list_r)
print(b1.countreview())
b1.newreview("best")
print(Book.list_r)
print(b1.countreview())
class Student:
    def __init__(self,_name, _roll_no, _marks):
        self.___name=_name
        self.___roll_no=_roll_no
        self.___marks=_marks
    def get_name(self):
       if self.___name!=None:
            return self.___name
    def get_roll_no(self):
        if self.___roll_no in range(1,101):
            return self.___roll_no
    def get_marks(self):
        if self.___marks>0:
            return self.___marks
s1=Student("shubham",99, 100)
print(s1.get_name())
print(s1.get_roll_no())
print(s1.get_marks())
class Shape():
    def area(self):
        pass
class Circle(Shape):
    def area(self,radius):
        area= 3.14*radius**2
        return area
class Rectangle(Shape):
    def area(self,length, breadth):
        self.length=length
        self.breadth=breadth
        area= self.length* self.breadth
        return area
class Triangle(Shape):
    def area(self,base, height):
        self.base=base
        self.height=height
        area=(base*height)/2
c1=Circle()
print(c1.area(10))
r1=Rectangle()
print(r1.area(10,20))
class Vehicle:
    def __init__(self,brand, model):
        self.brand=brand
        self.model=model
class Car(Vehicle):
    def __init__(self,seats, brand, model):
        super().__init__(brand,model)
        self.seats=seats
class Bike(Vehicle):
    def __init__(self,engine_cc, brand, model):
        self.engine_cc=engine_cc
        super().__init__(brand,model)
c1=Car("honda", "m10",10)
print(c1.model, c1.brand, c1.seats)
b1=Bike("ho", "k4", 7)
print(b1.model, b1.brand, b1.engine_cc)
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary():
        pass
class Intern():
    def calculate_salary(self,salary):
        self.salary=salary
        print(salary+10)
class FullTimeEmployee():
    def calculate_salary(self,salary):
        self.salary=salary
        print(salary+100)
class ContactEmploee():
    def calculate_salary(self,salary):
        self.salary=salary
        print(salary+10000)
I1=Intern()
I1.calculate_salary(100)
class Person:
    def __init__(self,name, age=0, address="None"):
        self.name=name
        self.age=age
        self.address=address
p1=Person("shubham")
print(p1.name)
p1=Person("shubham", 10)
print(p1.name, p1.age)
p1=Person("shubham", 10, "usa")
print(p1.name, p1.age, p1.address)
class Player():
    player_count=0
    def __init__(self,name, level):
        self.name=name
        self.level=level
        Player.player_count+=1
p1=Player("shubham","one")    
p2=Player("noni", "two")
p3=Player("nona", "three")    
print(p1.player_count)
class Herbivore:
    def __init__(self,name):
        self.name=name
class Carnivore:
    def __init__(self,age):
        self.age=age
class Omnivore:
    def __init__(self,eat):
        self.eat=eat
class Bear(Herbivore, Carnivore, Omnivore):
    def __init__(self,name,age,eat,category):
        Herbivore.__init__(self,name)
        Carnivore.__init__(self,age)
        Omnivore.__init__(self,eat)
        self.category=category
b1=Bear("bear", 10, "grass","everything")
print(b1.name, b1.age, b1.eat, b1.category)
f=open("sample.txt","r")
