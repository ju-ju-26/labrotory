"""
prob 1 :

bool(x)
error_name : name error

why: 1. x not defined

fix: 1. firstly x defined . x=2 / anything

2.direct data pass : print(bool(x))


prob 2:

name=input(int())
print(name)

error_name: user mistake error , terminal e aage theke y acta 0 thakbe

why : int() mean o , python 1st ly print er vitore ja ase tai print kore ,er jonne 0 thake

fix: int(input())

"""

"""
prob 3:

a=nyd
print(a)

error_name:name error

why:value not defined in quatation

fix: use '' / ""

"""
"""
problem:4

a="sks"
b=10
c=a+b
print(c)

error_name: type error
why: type are not same
fix: b is int , if b= str then solve the prob.

"""

"""
problem 5 :

s=(""/")   # i use "" " no space , i use all code in comment use 3"
print(s)

error_name:SyntaxError: unmatched ')'

why : python donot understand 

fix: use /"

"""
"""
problem 6 :

bool({[]})
error_name:TypeError: cannot use 'list' as a set element
 (hashable :"সেটের ভেতরে তুমি যে উপাদান বা মেম্বার রাখবে, তাকে অবশ্যই আজীবন অপরিবর্তনীয় (Immutable) হতে হবে। যাকে মেমরিতে লক করে রাখা যায়।"

প্রোগ্রামিংয়ের ভাষায় এই অপরিবর্তনীয় উপাদানগুলোকে বলা হয় Hashable। )

"সেটের ভেতরে তুমি যে উপাদান বা মেম্বার রাখবে, তাকে অবশ্যই আজীবন অপরিবর্তনীয় (Immutable) হতে হবে। যাকে মেমরিতে লক করে রাখা যায়।"

প্রোগ্রামিংয়ের ভাষায় এই অপরিবর্তনীয় উপাদানগুলোকে বলা হয় Hashable।

fix : সেটের ভেতরের উপাদানের নিয়ম: সেটের ভেতরের উপাদানটিকে অবশ্যই স্থির বা অপরিবর্তনীয় (Immutable/Hashable) হতে হবে (যেমন: সংখ্যা, স্ট্রিং, বা টুপল ())।

bool({()})

"""

'''
problem 7: 
bool(s)
print(bool())

error_name : name error 
fix : define s

s=input()
bool(s)
print(bool(s))

'''
'''
problem 8:

s="true"
print(int(s))

error_name: value error

why: invalid error

fix:  print(str(true))


'''

'''
problem 9 :

age=int(input("Your Age : "))

print("Your current age is : "+age)

error_name : type error

why : concatenation + only perform  when 2 str add

fix : print("Your current age is : "+str(age))

'''

"""
prob 10:

age=int(input("Your Age : "))

print("Your current age is : " + str(age)\n)

error_name:syntax error

why: escape sequence always perform in "" 

fix:print("Your current age is :\n" + str(age))
print("Your current age is : " + str(age) + "\n")
print("Your current age is :", age, "\n")

"""
"""
problem 11 :
int("23.55")
error_name:value error
why : python not convert any decimal point when it is str
fix : int(float("23.55"))

"""

"""
prob 12:


"""

"""
prob 13:

"""
"""
prob 14:


"""

"""
prob 15:

"""

"""
prob 16: 

"""

"""
prob 17: 

"""
"""
prob 18:

"""
"""
prob 19:

"""
"""
prob 20:


"""