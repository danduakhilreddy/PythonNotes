x=input("Enter the number1: ")
y=input("Enter the number2: ")
try:
    z=int(x)/int(y)
except Exception as e:
    print("exception occured: ",e)
    z=None
print("Division is: ", z)
# to handle specific exception instead of generic as Exception as e
#for divisio by zero write as 
try:
    z=int(x)/int(y)
except ZeroDivisionError as e:
    print("exception occured: ",e)
    z=None
print("Division is: ", z)

#Hanlding multiple exceptions
#lets handle exception , if x is not converted to int()
try:
    z=x/int(y)
except ZeroDivisionError as e:
    print('Division by zero exception')
    z=None
except TypeError as e:#this idenfified using e.__name__(print) then change Exception to that name(here TypeError)
    print('Type error exception')
    z=None
print("Division is",z)