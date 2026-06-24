#prime numer
"""num=int(input("enter a number: "))
if num<=1:
    print("not a prime number")
else:
    is_prime=True  
    for i in range(2,num):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        print("Is a prime mumer")  
    else:
        print("not prime")
#fibnoacci series
n=int(input("enter the number of items:")) 
a=0
b=1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c

#palindrome number
num=int(input("enter the number : "))
rem=0
rev=0
check=num
while num>0:
    rem=num%10
    rev=(rev*10)+rem
    num=num//10

    
if rev==check:

    print("Is palindrome number")
else:
    print("Is not palindrome") 

    #count number of digits 
count=0

num=int(input("enter a number:"))
temp=abs(num)
if temp==0:
    count=1
else:
    while temp>0:
        count+=1
        temp=temp//10
print("number of digits",count)  

num=int(input("enter  the number:"))
sum_digits=0
temp=abs(num)

while temp>0:
    digit=temp%10
    sum_digits+=digit
    temp=temp//10
print("sum of digits is:",sum_digits)   

num=int(input("enter  the number:"))
sum_digits=0
temp=abs(num)

while temp>0:
    digit=temp%10
    sum_digits*=digit
    temp=temp//10
print("sum of digits is:",sum_digits)

#atm

correct_pin=1234
balance=50000
attemps=0
while attemps<=3:
    pin=int(input("enter a pin:"))
    if pin==correct_pin:
        print("login successfull")
        while True:
            print("\n1.balance check")
            print("2.withdraw")
            print("3.deposite")
            print("4.exit")
            choice =int(input("Enter a choice:"))
            if choice==1:
                print("Balance:",balance)
            elif choice==2:
                amount=int(input("enter the withdrawal amount:"))  
                if amount <= balance:
                    balance -= amount
            elif choice==3:
                amount=int(input("enter the amount to deposit")) 
                balance+=amount       
                print("amount deposited successfully") 
            elif choice==4: 
                print("Thank you")
                break
            else:
                print("invalid choice")
            break

        else:
            attemps+=1
            print("Account blocked") 

else:
    print("Account Disalbled ")


#seat available system

available_seats=50
book=int(input("how many seats to book"))
if book<=seats:
    seats = seats-book
    print("booking successfull")
    print("Available seats:",seats)
else:
    print("seats not avalilabe")   




available_seats=20
while available_seats>0:
    print("Avaialable seats are:",available_seats)
    book_seats=int(input("enter the number of seats to e booked:"))
    if book_seats<=available_seats:
            available_seats-=book_seats
            remaing_seats=available_seats
            print("seats are booked successfully")
            print("remaining seats are:",remaing_seats)
    else:
            print("seats are not available")  
    choice=input("do you want to contine(yes/no):").lower()   
    if choice=="no":
            break
print("booking closed")  
for i in range(1,20):
    if i%3==0 and i%5==0:
        print("fizzBuzz")
    elif i%3==0:
        print("fizz")  
    elif i%5==0:
        print("buzz")
    else:
        print(i)  
#find the largest and smallest numer in a list  

numbers=[]
n=int(input("enter the number of elements to be inserted"))
for i in range(n):
    num=int(input(f"enter the number{i+1}:"))
    numbers.append(num)
largest=numbers[0] 
smallest=numbers[0] 
for num in numbers:
    if num>largest:
        largest=num
    if num<smallest:
        smallest=num
print(f"largest number in the list is {largest}") 
print(f"smallest number in the list is {smallest}")

numbers=tuple(map(int,input("Enter The Number To Be Iserted:").split()))
element=int(input("Enter The Element To Be Count:"))
count=0
for item  in numbers:
    if item==element:
        count+=1
print("Tuple Elements Are",numbers) 
print(f"Occurence of{element}is:{count}")   

numbers=tuple(map(int,input("Enter The Number To Be Iserted:").split()))
target=int(input("Enter The Target Sum:"))
for i in range(len(numbers)):
    for j in range(i,len(numbers)):
        if numbers[i]+ numbers[j]== target:
            print((numbers[i],numbers[j]))


#reverse a dictionary

data={"a":1,"b":2,"c":3}
reverse_data={}
keys=list(data.keys())
for key in keys[::-1]:
    reverse_data[key]=data[key]
print(reverse_data)  """


#Exception





                  
    
        








        


   
     

        
    




     
