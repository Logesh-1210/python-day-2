## Type Casting . 
x='12' 
print(type(int(x)), int(x))

y="Logesh"
print(type(y))

## Operator and the Expression :

def maths():
    a=12 
    b=34 
    def Evl():
       print(a+b)
       print(a-b)
       print(a*b)
       print(a%b)
       print(a**b) 
       print(a//b)
    Evl()
maths()

## Comparision Operator :

a = 12
b= 23
print(a==b) 
print(a!=b) 

## Logical Operator : 

a= True
b= False

print(a and b)
print(a or b)
print(not b)


## Input function :

a=int(input("Enter the Value :"))
b=int(input("Enter the Value :"))
print(a+b)

## scheduling :

import sys

if len(sys.argv) == 2 :
    print("Usage : Python of the email_generator.py using of the first name and last name")
    sys.exist()

full_name = " ".logesh(sys.argv[1:])
print(full_name)

email = full_name.lower().replace(old:" ",__new:".")+"@company.gmail.com"

## String . 

student = logesh
print(student.upper())
print(student.capitalize())
