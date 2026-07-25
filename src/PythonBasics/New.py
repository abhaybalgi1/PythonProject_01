# user_input=input("Enter your name")
#
# def user_name(name):
#     print("Hi",name)
#
# user_name(user_input)

import math
# built in function

# result= max(3,4)
# print(result)

#2. No returm type with argumnet parameter

# def name(name1="A" , name2="B"):
#     print("Hello", name1, name2)
#
# name(name1="A" , name2="B")
# name(name1="Aditi")
# name(name1="Abhay" , name2="B")
# name()

num1=int(input("Enter number 1\n"))
num2=int(input("Enter number 2\n"))
num3=int(input("Enter number 3\n"))

def sum_of_3(n1=100,n2=200,n3=300):
    return n1+n2+n3

result =sum_of_3(num1,num2,num3)
result1=sum_of_3()
result2=sum_of_3(n1=20)
# print(result)
print(result1)
print(result2)