#Two number as input print their sum,difference, product,and quotient
a=int(input("Enter Number : "))
b=int(input("Enter number : "))
print("sum=",a+b)
print("diiference=",a-b)
print("product=",a*b)
print("division4",a/b)

#printfloor devision (a//b) and remainder(a%b)
a=15
b=4
print(a//b)
print(a%b)
print(a/b)
print(a**b)

# A shopkeeper sells a pen for rupees 15 and  notebook for rupees 40.Write a program to calculate the total cost if student buys 3 pens and 2 notebooks.
pen=15
notebook=40
total_cost =3*pen+2*40
print(total_cost)

#Calculate average of 5 numbers
a=int(input("Enter num : "))
b=int(input("Enter num : "))
c=int(input("Enter num : "))
d=int(input("Enter num : "))
e=int(input("Enter num : "))
sum=a+b+c+d+e
print(sum/5)

#print Squre,cube and square root of number
a=int(input("Enter number : "))
print(a**2)
print(a**3)
print(a**0.5)

#WAP to convert total seconds entered by user into minutes and seconds.
sec=int(input("Enter number"))
print("minutes=",sec//60)
print("seconds=",sec%60)

# 7. A car travels 120km in 3 hour. WAP to calculates its average speed (distance/time)
distance=120
time=3
speed=distance/time
print(speed)

# 8. WAP that asks the user for Two integers and print whether the first number is a multiple of the second number(using%).
a=int(input("enter num "))
b=int(input("Enter num "))
print(a%b==0)

#9. WAP to calculte the simple interest given:p=principle,r=rate of interest,t=time in years
P=2
R=4
T=6
SI=(P*R*T)/100
print(SI)

#10. WAP that takes two floating point numbers as input and prints their rounded quotient(using//for floor division)
a=int(input("enter number"))
b=int(input("enter number"))
print("rounded quotient",a//b)