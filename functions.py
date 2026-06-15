"""#syntax
def function_name(parameters:)
code  to be executed


def greeting(user_name,age):
    print(f"welcome {user_name} your age {age} old.")
user_name=input("enter name:")
age=int(input("enter age:"))
greeting(user_name,age)

def addition(num1,num2):
    return num1+num2

num1=int(input("enter first number:"))
num2=int(input("enter second numer:"))
result=addition(num1,num2)
print(result)


def multiply():
    num1=int(input("enter  first number:"))
    num2=int(input("enter second number:"))
    return num1*num2

result=multiply()
print(result)

#user defined/ pre defined
user defined 2 types
with arguments and without arguments
with arguments 3types
positional ,keyword ,default 


def book_ticket(movie_name,customer_name,seat,ticket_price):
    total=seat*ticket_price
    return(f"{customer_name}booked{seattickets for {movie_name}total amount:{total}")
print(book_ticket("avatar","son",8,250))


print("\n keyword arguments")
def customer_details(name,age,city):
    print(f"Customer_name {name}\n Customer_age{age}\n Customer_city{city}")
customer_details(name="blessin",city="tvm",age=21) 




print("\ndefalut arguments")

def booking_status(status="confomed",screen="screen 1", customer_name=):
    print(f"{customer_name} s booking status:{status} ")
    print(f"screen allocated:{screen}")
booking_status("pending","screen 2","akku")

#multiple arguments
def calculate_bill(*ticket_prices):
    print(f"ticket_prices: {ticket_prices}")
    print("total_bill:" ,sum(ticket_prices))
calculate_bill(10,20,30,40,50)


    #print(\n multiple arguments)

def passenger_info(**details):
        print(f"passenger informaton:")
        for key,values in details.items():
            print(f"{key} : {value}")

 passenger_info(passenger_name="blessin:",passenger_age=21:,passenger_destination="tvm",payment_details="pending






#biltin function

print(len("blessin"))
print(sum([10,20,]))
print(max([32,45,67,34]))
print(min([3,4,5,6]))
print(sorted([30,45,6,7,9,]))
print(sorted([30,45,6,7,9,],reverse=True))



quantity=0
price=0
def calculate_food_amount(quantity,price):
    quantity=int(input("enter quantity:"))
    price=float(input("enter price of per item:₹"))
    total_amount=quantity*price
    return total_amount
    
    
amount=calculate_food_amount(quantity,price)
print("total food amount:₹",amount)



languages=[("malayalam","english","hindi","tamil")}
print(sorted(languages))
print(sorted(languages,reverse=True))

print(sorted(language,key=len))
print(sorted(languages,key=len,reverse=True))

#enumerate()

LEGB=LOCAL ENCLOSING GLOBAL BULIDING
local variable

def student_details():
    name="son"
    print("student name:",name)
student_details()



#global varable
collage_name="Emc Collage tvm"
def display():
    print("collage name:",collage_name)
display()  

#enclosing
def department():
    department_name="computer science"
    def student():
        print("department name : ",department_name)
    student()
department()

#billing system

tax=5
def shopping():
    discount=100
    def bill():
        amount=1000
        total_amount=amount-discount+tax
        print(f"Amount:{amount}\nDiscount:{discount}\nTax:{tax}\ntotal_amount{total_amount}")
    bill() 
shopping() 

#factorial

def factorial(num):
    if num==1:
        return 1
    else:
        return num*factorial(num-1) 
print(factorial(5))  


5*factorial(4)
4*factorial(3)
3*factorial(2)
2*factorial(1)
1*2=2
2*factoral(2)
3*2=6
4*factorial(3)=4*6=24
5*factorial(4)=5*24=120
direct way

number=int(input("enter a number:"))
factorial=1
for num in range(1,num+1):
    factorial=factorial*num
print(num)  

def add(a,b):
    return a+b
print(add(3,5))

syntax

lambda arguments:expressio


add=lambda a,b:a+b
print(add(20,45))


square=lambda num:num*num
print(square(4))

largest=lambda a,b:a if a>b else b
print(largest(2,56))"""







    


    


       






    





     










