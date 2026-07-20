"""
problem 01:
length = float(input("Length : "))
Width = float(input("Width : "))
Area = (length * Width)
perimeter = 2(length + Width)

print("Area is : ",Area)
print("Perimeter is : ",perimeter)

error_name:Type error

why : in perimeter not use *

fix : 2*(length + Width)

"""

"""
prob : 2
principal = float(input("Principal : "))
rate = float(input("Rate : "))
time = float(input("Year : "))

interest : principal * rate * time

error_name : value error

why : interest variable k = operator dia assign kora hoy na

fix : interest = principal * rate * time



"""

"""
prob : 3

principal = float(input("Principal : "))
rate = float(input("Rate : ")) # if user input 4%
time = float(input("Year : "))

interest = principal * rate * time

error_name :value error

why : float can't read %

fix :next lvl e 


"""

"""
prob : 4

bangla = float("Your Bangla marks : ")
english = float("Your English marks : ")
math = float("Your Math marks : ")
higher_math = float("Your Higher Math marks : ")
physics = float("Your Physics marks : ")
print("/n/n")
average = (bangla+english+math+higher_math+physics)/5

print("Your Average Marks : ",average)

erroe_name: value error

why: float cannt read str

fix : use input()

"""

"""
prob : 5

a= 12
g=()

print(a+g)
error_name : Type error

why : 2 diiferent type 

fix : if we type casting , 2 variable if int int or tuple tuple 

print(a+len(g))# len(g) func tupel er size count kore acti int obj return kore

#so int + int : no error

or ,

a=(12,) #tuple , "," eta dia tuple bujay
g=()
print(a+g)# no errpr

"""
"""
prob : 6
age = input("Your age :")
next_year_age=age+1
error_name= type error
why:input always str
fix:type casting


"""
"""
prob :7
int(25.5)
error_name: value error
why : float not identify "." 
fix : str k first e float ,then int
int(float(25.5))


"""

"""
prob : 8
length=float(input("Length : ")) #user enter nothing
error_name : value error
why : float not identify 

fix : next lvl

"""
"""
prob : 9
result=(10>"5")
error_name : type error
why: ">" use only for int / float ,not for str
fix:10>int("5")

"""