name=input("Your Name : ")
total_marks=int(input("Your Total Marks : "))
bangla = float(input("Your Bangla marks : "))
english = float(input("Your English marks : "))
math = float(input("Your Math marks : "))
higher_math = float(input("Your Higher Math marks : "))
physics = float(input("Your Physics marks : "))
print("\n\n")
average = (bangla+english+math+higher_math+physics)/5
obtained_marks =(bangla+english+math+higher_math+physics)
percentage=(obtained_marks/total_marks)*100


print("Your Average Marks : ",average)
print("Your Obtained Marks : ",obtained_marks)
print("Your Percentage : ",percentage)