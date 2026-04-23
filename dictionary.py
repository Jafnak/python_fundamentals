# Accessing using key

student={"name":"Alice","age":21,"course":"Python"} 

# while choosing keys in dictionary only immutables can be taken as keys 
# d={1:2,4:2}
# print(d)
# print(student['age'])
# print(student['name'])
# # print(student['mark'])
# print(student)

# get()
# print(student.get("age"))
# print(student.get("grade"))
# # keys()
# print(student.keys())
# # values()
# print(student.values())
# # items
# print(student.items())

# in operator
# if "course" in student:
#     print("key exists!")
# else:
#     print("key not found")

# update using key 
# student['name']

d={1:2,'hi':8,3:"hello","good":"morning "}
# d[7]=22
# d.update({66:5,'course':'python'} )
# print(d)

# # removing -pop()
# d.pop(3)
# print(d)
# # popitem()
# d.popitem()
# print(d)

# # del
# del d[3]
# print(d)

# clear()

# d.clear()
# print(d)

# num={1:1,2:4,3:9,4:16}
# for i in num:
#     print(i)

# for i in num.keys():
#     print(i)
# for i in num.values():
#     print(i)
# for i in num.items():
#     print(i)

# num={1:1,2:4,3:9,4:16}
# for i,j in num.items():
#     print(i,':',j)

# copy
# num={1:1,2:4,3:9,4:16}
# numbers=num.copy()
# numbers=dict(num)
# print(numbers)

# NESTED DICTIONARY

student1={"name":"Alex","age":21,"course":"Python"}
student2={"name":"boe","age":22,"course":"C"}
student3={"name":"Cath","age":23,"course":"Java"}

# One dictionary containing the three

# students={
#     "student1":student1,
#     "student2":student2,
#     "student3":student3
# }

# # printing nested dictionary
# print(students)

# # Accessing data from nested dictionary

# print(students["student1"]["name"])

# print(students["student2"]["course"])

# print(students["student1"]["age"])

# fromkeys() with value
# keys=['a','b','c'] 
# d=dict.fromkeys(keys)

# wap to create dict by considering integer values between 1 to 10 for that square of integer value should be the value of that key
print({i:i**2 for i in range(1,10)})
# wap to print number and its square if the number is even else cube of that number between 1 to 10
print({i:i**2 if i%2==0 else i**3 for i in range(1,10)})