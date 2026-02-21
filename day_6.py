# print("hello world")
# unit=int(input("Enter the unit consumed : "))
# if unit<=100:
#     am=unit*5
#     print("Amount is: ",am)
# elif unit<=200:
#     am1=unit*7
#     print("Amount is : ",am1)
# else:
#     am2=unit*10
#     print("Amount is : ",am2)
#----------------------------------------------------------------------------------------------------------------------------------------------------
# a=int(input("Enter:"))
# b=int(input("Enter:"))
# c=int(input("Enter:"))
# if a==b and b==c:
#     print("a is equal to b and c")
#     print("triangle is equilateral")
# else:
#     print("not equal")
# if a==b or b==c or a==c:
#     print("Two sides are equal")
#     print("isosceles")
# else:
#     print(" scelene triangle")
#-------------------------------------------------------------------------------------------------------------------------------------------------------
# st="ullas"    
# sp="new123"

# name=str(input("Enter user name: "))
# password=str(input("Enter password: "))

# if name==st and password==sp:
#     print("'login successful'")
# else:
#     print("'Invalid User name'")
#     print("'Invalid Password'")
#-----------------------------------------------------------------------------------------------------------------------------------------------------------
year=int(input("Enter year : "))
if year % 400 == 0 :
    print("Leap year")
elif year %4 ==0 and year%100!=0:
    print(" Leap year")
else:
    print("not a Leap year")
