# -*- coding: utf-8 -*-
"""
Created on Sun Oct 18 19:12:18 2026

@author: PC123
"""

print("helia")


a="helia"
print(a)

x=5
z=4
print(x*z)

print(x/z)

print(type(x))

b=3.15
#print(type(b))

c="helia"

print(type(c))
"""
n=input("لطفا نام خود را وارد کنید")
print(n)

f=input("لطفا نام خانوادگی خود را وارد کنید")
print(f)


n=int(input("عدد را وارد کن"))
nz=int(input("عدد دوم"))

print(n+nz)
print(n*nz)
print(n/nz)


name="helia"
print(name)
print(type(name))
print(len(name))

word="helia"

print(word[0])
print(word[3])
print(word[4])

print(word[0:3])
print(word[1:5])




n="123456789"

print(n [0:9:2])

print(n [:7])
print(n[-1])

m="mirzaei"
print(m[2:])

print(name.upper())

n2="HELIA"
print(n2.lower())

name2=input("لطفا نام خود را وارد کنید")
print(name2.upper())

print(name2.capitalize())

number=1.3
print(type(number))

num1=float(input("enter your number1"))
num2=float(input("enter your number2"))
print(num1+num2)

"""
"""
new_list=["helia", "nazanin", "neda"]

new_list.append("ali")
print(new_list)

a=[1, 5, 4, 6]
a.append(7)
print(a)

s=[5, 8, 4]
s.clear()
print(s)

s.append(9)
print(s)

print(s[0])

pasta=100
t=4
n=20
te=2 
h=(pasta*t)+(n*te)
print(h)
m=h/4
print(m)

k=5.2 
print(type(k))

v="3.14"
print(type(v))

name=["fatemeh","helia"]
print(name[0])

print(len(name))

print("helia"*3)
"""
"""
mylist=["nazanin", "helia","neda","lale"]
mylist.pop()
print(mylist)

food=["pasta","kabab", "koko"]
food.remove("koko")
print(food)

name=["ali","helia","fatemeh","lale"]
print("behnam" in name)

name1=["ali","hasan","hosin","maryam"]
name1[1]="neda"
print(name1)

my_number=[1, 45, 13, 8, 16]
my_number.sort()
print(my_number)
#tartib kardan adad ya hrof
"""
"""
name5="helia"
lastname1="mirzaei"
age=16
print(f"{name5}{lastname1} and are you {age} old")
#agar {f} ghabl az print amad meghdar ra be ma midahad_format kardan

my_list=[1, 4, 5, 6]
print(my_list)
print(len(my_list))
print(my_list[2])
print(type(my_list))

my_list.append(5)
print(my_list)

my_set={1, "ali", "reza", 9}
print(type(my_set))
print(my_set)
my_set.add("ahmad")
print(my_set)
#set andis nadarad _tartib mohem nist_dar set ha moghdar tekrary vojod nadadrad_add moghdar ezaf mikonad 

myset={1, 5, 9}
myset2={5, 6, 7}
print(myset.union(myset2))
#union ajtema ra be ma midahad

print(myset.intersection(myset2))
#اشتراک مجموعه یا لیست را به ما میدهد

print(myset-myset2)
#به طور ساده عضو هایی که در مای ست است ولی در مای ست2 نیست را به ما می دهد

print(myset.difference(myset2))
#بازهم عضو هایی که در مای ست است ولی ولی در مای ست2 نیست را به ما می دهد
"""
"""
my_list1={1,3,4,5}
my_list2={6,7,3,9}
print(my_list1)
print(type(my_list1))
my_list1.add(10)
print(my_list1)
my_list1.add("ali")
print(my_list1)
print(my_list1.union(my_list2))
print(my_list1.difference(my_list2))
print(my_list1.intersection(my_list2))
print(my_list1-my_list2)
print(2 in my_list1)
print(1 in my_list1)
print(len(my_list1))
my_list1.add("hasan")
print(my_list1)
my_list1.update({"ahmad","reza"})
print(my_list1)
my_list1.remove("ahmad")
print(my_list1)
my_list1.pop()
print(my_list1)
my_list1.clear()
print(my_list1)
"""
"""
name=(1, 2, "ali", "ahmad")
print(type(name))
#تاپل ها را به هیچ عنوان  نمیتوان تغییر داد
a=(10,)
print(type(a))
print(len(a))
#لن طول را به ما میدهد
#برای اینکه پایتون تشخیص بده متغیر ما تاپل است از , استفاده می کنیم
print(name[2])
#میخواهیم ایندکس دوم یعنی علی را به ما بدهد
print(name[0:2])
#میخواهیم بگوییم ایندکس صفر تا دوم را به ما بده یعنی ایندکس 2 جز آن نیست و : یعنی (تا)

list_1=("shiraz", "mashhad", "kerman", "yazd")
print(type(list_1))
print("shahrbabak" in list_1)
#میخواهیم چک کنیم ببینیم این عنصر در تاپل است یا خیر
b=list(list_1)
print(b)
#تاپل را به لیست تبدیل میکند و ما میتوانیم عنصر های ان را تغییر دهیم
b.append("pariz")
print(b)
b=tuple(b)
print(b)
#باز لیست را به تاپل تبدیل میکنیم
person=("helia", 16, "kerman")
name, age, city= person
print(name)
print(age)
print(city)

scores=(18, 16, 20, 14, 17)
total=sum(scores)
average=total/len (scores)
print("total:", total)
print("average:", average)
#میخواهیم اعداد داخل متغیر را جمع کند و بعد تقسیم بر همه اعداد کند تا میانگین ان را به دست بیاوریم
#sum یعنی جمع کردن اعداد داخل متغیر
numbers=(15, 8, 25, 12, 30, 5)

maximum=max(numbers)
minimum=min(numbers)
print(maximum)
print(minimum)
"""
"""
#بخش دیکشنری:
nomre={"riazi":18,
       "adabiat":20,
       "zaban":13}
print(nomre["riazi"])
print(type(nomre))
print(len(nomre))
#دیکشنری شامل کلیداست مثل ریاضی که کلید میتواند شامل استرینگ یا عدد باشد 
#و دیکشنری شامل مقداراست مثل 18 که همه تابع ها شامل آن میشود میتواند float, int,... باشد.
"""

nomre2={
    "helia":
        {"riazi":18,
         "adabiat":20,
         "progeram":19},
    "nazi":
            {"riazi":20,
             "adabiat":15,
             "proggeram":14}
            }
print(nomre2["helia"]["riazi"])

#در دیکشنری برای پرینت ابتدا باید متغیر بعد باید کلید و بعد باید مقدار را بدهیم
print(nomre2["helia"]["adabiat"])

print(nomre2.keys())
print(nomre2.values())