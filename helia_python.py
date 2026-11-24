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
'''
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
#keysکلید هارا به ما نشان میدهد 
print(nomre2.values())
#valuesمقدار را به ما نشان میدهد
print(nomre2.items())
 #item کل آیتم ها را به ما نشان میدهد
 
student={
     "name":"ali",
     "age":20
}
print(student["name"])
print(student["age"])

student["age"]=25
print(student["age"])

student["city"]="teh"
print(student.items())

a=6
#یک مساوی برای مقداردهی است
a==6
#برای چک کردن است


#درست کردن فایل
file=open("test.text","w")
file.write("hello helia")
file.write("\nhi nazanin")

file.close()
#نوشتن
#تکست یک فرمت است
print("------------------------")

file=open("test.text","r")
file1=file.read()
print(file1)
file.close()
#خواندن
print("------------------------")

file=open("test.text", "a")
file.write("\nhi python \nhi world")
file.close()
#اضافه کردن
#w یا r .. یک مود است
#برای اینکه نخواهیم دستی فایل را کلوز کنیم خودش به صورت اتوماتیک کلوزشه روش پایین
with open("test9.text","w")as file9:
    file9.write("hello dorsa")

with open("test9.text","r")as file9:
    data=file9.read()  
    print(data)
    
with open("test.text", "r")as file:
    line = file.readlines()
    print(line)

name=input("enter your name:")
age=input("enter your age:")
with open("name.text","w")as file:
    file.write(name)
    file.write(age)
    
"""
#درست کردن فایل
file=open("test.text","w")
file.write("hello helia")
file.write("\nhi nazanin")

file.close()
#نوشتن
#تکست یک فرمت است
print("------------------------")

file=open("test.text","r")
file1=file.read()
print(file1)
file.close()
#خواندن
print("------------------------")

file=open("test.text", "a")
file.write("\nhi python \nhi world")
file.close()
#اضافه کردن
#w یا r .. یک مود است
#برای اینکه نخواهیم دستی فایل را کلوز کنیم خودش به صورت اتوماتیک کلوزشه روش پایین
with open("test9.text","w")as file9:
    file9.write("hello dorsa")

with open("test9.text","r")as file9:
    data=file9.read()  
    print(data)
    
with open("test.text", "r")as file:
    line = file.readlines()
    print(line)

name=input("enter your name:")
age=input("enter your age:")
with open("name.text","w")as file:
    file.write(name)
    file.write(age)
    
    
"""bool"""

a=True
print(type(a))
#بول ها درست و غلط هستند

name="helia"
print(name=="HELIA")
#چک کن ببین این دونام باهم مساوی است یا خیر جواب خیر است زیرا پایتون به حروف کوچک و بزرگ حساس است

age=30
print(age<20)
#جواب نادرست است

my_list=["fatemeh", "helia", "hamed"]
print("helia" in my_list)
#برای چک کردن اینکه هلیا در لیست است یا خیر

number1=int(input("enter your number:"))
print(number1 % 2==0)
#زوج بودن عدد را چک میکند اگر زوج بود نتیجه درست است

city=input("enter your city:")
age=int(input("enter your age:"))
print(age > 18 and city =="shiraz")
#اگر سن 18 و در شهر شیراز بود نتیجه درست بدهد_همه شرط ها باید درست باشد تا نتیجه درست بدهد

city=input("enter your city:")
age=int(input("enter your age:"))
print(age > 18 or city =="shiraz")
#اگر سن 18 یا در شهر شیراز باشد نتیجه درست باشد _ یکی از شرط ها باید درست باشد

city=input("enter your city:")
age=int(input("enter your age:"))
print(age >= 18 and city =="shiraz")
#اگر بخواهیم 18 جز نتیجه درست باشد باید =< بگذاریم

#سن را از کاربر بگیر اگر زیر 18 بود پزینت کن بچه اگر کوچکترمساوی 30 بود پرینت کن مسن 
age=int(input("enter your age:"))

if age<18:
    print("salam bache")
if age>=30:
    print("salam moosen")
"""
"""
sen=150
if sen <18:
    print("salam bache")
elif sen<40:
    print("salam miansal")
elif sen<90:
    print("salam moosen")
elif sen<150:
    print("wow")
else:
    print("bikhial")
"""
"""
#برنامه ای بنویسید برای یک تیم فوتبال
#اگر گل زد به گل اضافه کند
action="gool"
socer=0
if action=="shoot":
    print("oh shoot kard")
elif action=="paas":
    print("paas add be dostesh")
elif action=="gool":
    print("gooool")
    socer+=1
else:
    print("chekardi")
if socer>0:
    print(f"win:{socer}")
else:
    print("bazi badi bood")
"""
"""
#عدد بگیر اگر زوج بود پرینت کن زوج در غیر این صورت پرینت کن فرد
number=int(input("enter your number:"))
if number %2==0 :
    print("even")
else:
    print("odd")
"""