"""store_data=open("newfile.txt","w")
store_data.write("welcome to python programing")
print(store_data)
store_data.close()

=open("newfread_dataile.txt","r")
print(read_data.read())
read_data.close()

append_data=open("newfile.txt","a")
append_data.write("\n python is a interprerted language")
print(append_data)
append_data.close()

read_data=open("newfile.txt","r")
print(read_data.read())
read_data.close()

#context manager 
with open("newfile.txt","r") as f:
    print("current position:",f.tell())
    f.read(6)
    print("after read  position:",f.tell())
    f.seek(4)
    print("After seak: ",f.tell())
    print(f.read()


with open("car.jpg","rb")as data:
    image_read=data.read()
    print(image_read)

tech=open("delet_file.txt","x")
print(tech)
tech.close()



file_path="delet_file.txt"
import os
if os.path.exists(file_path):
    os.remove(file_path)
    print(f"{file_path}deleted succesfully")
else:
    print("file does not exist.")

#serilaization and deserialization

import pickle
datta={
    "students": ["messi", "ronaldo","neymar"],
    "marks": (50,45,70),
    "subjects":{"maths","english","hindi"}
    }
#serialization-saving data to file
with open("user_details.pkl","wb")as f:
    pickle.dump(data,f)
   
print("data is serialized into user details",data)

with open("user_details.pkl","rb")as file:
    loaded_data=pickle.load(file)
    print("data read from the pickle:",loaded_data)
    """
import pickle
data={
    "students": ["messi", "ronaldo","neymar"],
    "marks": (50,45,70),
    "subjects":{"maths","english","hindi"}
    }
dump_data=pickle.dumps(data)
print("data is serialized to bytes:",dump_data)


load_data=pickle.loads(dump_data)
print("deserialization data:",load_data)