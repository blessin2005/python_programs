"""print("first statement")
print("second year")
print("third month")
print("fourth week")
try:
    value1=10
    value2=0
    value_3=value1/value2
    print(value_3)
except ZeroDivisionError:
    print("Denominator Cannot Be Zero")   
print("fifth day")
print("sixth hour of the day")

numerator=int(input("enter the number:"))
denominator=int(input("enter the denominator:"))
try:
    quotient=numerator/denominator
except ZeroDivisionError:
    print("denominator cannot be zero")    
else:
    print(quotient)"""

#type error
"""try:
    num1=15
    num2="25"
    add=num1+num2
    print(add)
except  TypeError:
    print("string cannot be added with integer value")

print("index error")
appointment_id=[101,102,103,104]
try:
    print(appointment_id[8])
except IndexError:
    print("index out of range")



print("key error")
book_details={
    "book_id":160,
    "book_name":"bible",
    "book_author":"jesus"
}
try:
    print(book_details["ISBN no"])
except KeyError:
    print("key not found")   
try:
    with open ("sample_file.txt","r")as f:
     print(f.read()) 
except FileNotFoundError:
   print("file not found in directory")




try:
    from  math import square
except ImportError as e:
    print(e)  


try:
    greet=int("hello")
except ValueError as a:
    print(a)


user_value="Wlecome"
try:
    print(user_value.add())
except AttributeError as a:
    print(a)   

try:
    print(person)
except   NameError as a:
    print(a)  
    

# multiple exception
try:
    print("multiple Exception")
    greet=int("hello")
except ValueError as f:
   print(f)
except ImportError as e:
   print(e)  


   #another method
try:
    print("multiple Exception")
    greet=int("hello")
except(ValueError,ImportError) as e:
    print(e) 

#finaly
numerator=int(input("enter the number:"))
denominator=int(input("enter the denominator:"))
try:
    quotient=numerator/denominator
    print(quotient)
finally:
    print("executed normally") """

#linear search
print("linear search")
user_marks=list(map(int,input("enter the elements to be inserted:").split()))
search_elements=int(input("enter the elements of search"))
for  i in  range(len(user_marks)):
    if user_marks[i]==search_elements:
        print(f"element found at position{i+1}")
        break
    else:
        print("element not found")

 





