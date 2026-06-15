"""username="blessin"
# 0  1  2  3  4  5  6 
# b  l  e  s  s  i  n
# -7 -6 -5 -4 -3 -2 -1
print("username:",username)
print(username[2])
print(username[-5])
print(username[6])

data = "python is a programing language"
print(data[9::-1])
print(data[7])
print(data[: : 5])"""


"""car="Alto is power"
print(car.upper())
print(car.lower())
print(car.capitalize())
print(car.title())

print(car.startswith("a"))
print(car.endswith("o"))
print(car.replace("is","was"))
#car[3]="a"
#print(car) is not working
print(id(car))
uppercase=car.upper()
print(id(uppercase))   

#list
user_data=["blessin",21,"tvm","male"]
user_data.insert(2,"emc")
user_data.append("friends")
user_data.extend("python")

print(user_data)
user_data.append(["English","Malayalam","Tamil"])

print(user_data)
user_data.extend(["java","c","c++"])

print(user_data)
print(user_data[12])
print(user_data[12][0])

user_data.remove("male")
print(user_data)

user_data.pop(2)
print(user_data)


user_data.reverse()
print(user_data)

#user_data.sort()
#print(user_data)

tuple1=(10,20,30,40)
print(tuple1)
nested_tuple=((4,5,6,7),21,"blessin","tvm")
print(nested_tuple)
#try out indexing slicing
# try out immutability


person=("blessin",21,"tvm")
name,age,place=person
print(name)
print(age)
print(place)

number=(10,20,30,40,50)
a,b,*c=number
print(a)
print(b)
print(c)

d,*e,f=number
print(d)
print(e)
print(f)

value=(2,3,4,5,6,2,6,2,5,6,2,6)
print(len(value))
print(value.count(6))
print(value.index(3))
print(value[3])

userdata=input("enter a string : ")
count=0
for item in userdata:
     count+=1
print(count)

print("the first non repeating  character in a string: ")
user_input=input("enter a string")
count=0
for item in user_input:
    if user_input.count(item)==1:
        print("first non repeating character",item)
        break
else:
     print("there is no non repeating character") """

#student1={"english","hindi","malayalam"}
#student2={"english","hindi","python"}
"""student3={"urdu","python"}
student1.add("c")
#print(student1)
student1.update(["css","java"])
#student1.add(["html","django"])
#print(student1)

student1.add("malayalam")
print(student1)

student1.remove("hindi")
print(student1)
#student1.remove("javascript")
#print(student1)

student1.discard("javascript")
print(student1)

student1={"english","hindi","malayalam"}
student2={"english","hindi","python"}
print(student1.union(student2))
print(student1.intersection(student2))
print(student1.difference(student2))


print(student1 | student2)
print(student1 & student2)
print(student1 - student2)


set1={1,2,3}
set2={7,8,9}
set3={4,5,6}

print(set1.isdisjoint(set2))
print(set2.isdisjoint(set1))

#frozenset

fs1=frozenset("blessin")
fs2=frozenset([21,22])
fs3=frozenset((10,20,30))
print(fs1)
print(fs2)
print(fs3)

#dictonary

student={
     "name":"blessin",
     "age":21,
    " place":"tvm"

}
print(student)
print(student["name"])
print(student.get("marks"))
student["marks"]=50
print(student)
student.pop("age")
print(student)
del student["name"]
print(student)
student.update({"hobby":"play football"})
print(student)

info=dict(city="tvm",location="kallikadu")
print(info.keys())
print(info.values())
print(info)"""


employee={
     "emp1":{

          "name":"blessin",
          "age" :21
     },
     "emp2":{
           "name":"messi",
           "age" :38
     },
     "emp3":{
          "name":"neymar",
          "age" :36
     },
      "emp4" :{
           "name":"son",
           "age" :24

     }





}

print(employee["emp3"]["name"])

















