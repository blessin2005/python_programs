#syntafor variable in sequence:
#code to be executed
"""word=input("enter an word")
for letter in word:
  print(letter,end=" ")
       
       
for element in [1,2,3,4]:
    print(element)"""
#using range function
"""for variable in range(start,stop,skip):
    code to be executed
    for element in range(11):
        print(element)

for element in range(5,16):
    print(element)
for element in range(10,26,5):
    print(element)
    
for elements in range(1,10,-1):
     print(elements)
    
for elememts in range(1,10,-1):
     print(elements)

for elements in range(17,3,-1):
     print(elements)"

num=int(input("enter a number:"))
for elements in range(1,11):
    print(elements, "*",num,"=",num*elements)    
    print(f"{i} * {num}={num*i}

print(f"{i}* {num} ={num*i}") ''' #printing using formatting string



#syntax while loop


while condition:
code to be executed

value=1
while value <=10:
    print(value)
    value+=1



value=1
sum=0
iteration=int(input("enter the number of iteration"))
while value <= iteration:
    sum+=value
    value+=1
print(sum)





# reverse a numer
step 1 :getting the last digit
#165 % 10=5
#step 2:remove the last digit
#165/10=16
#step 3:bulid reversed number
#reverse=0
#reverse=reverse*10+5

number=int(input("enter the number to get reverse:"))
reverse=0
while number>0:
    reminder=number %10
    reverse=reverse*10+reminder
    number//=10
print(reverse) 

total_salary=0
for i in range(1,6):
    salary=float(input(f"enter the salary of employee {i}:"))
    total_salary +=salary
print("total salary expenditure:₹",total_salary)



number=165
165>0 is true
remider=165%10 is 5
reverse=reverse*10+5=5
number=165/10=16
still number is greater than 0

number=16
165>0is true
reminder=165%0 is 6
reverse=5*10+6=56
number=165/10=1


numer=1
1>0 is true
reminder=1%0=1
reverse=56*10+1
numer=1/10=0"""







#number of 9s from 1to 100


count=0
for number in range(1,101):
    temp=number
    while temp>0:
        digit=temp%10
        if digit==9:
            count+=1
        temp//=10
print("total number of 9s:",count) 









    













