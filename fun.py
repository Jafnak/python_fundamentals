# def display():
#     print("Hello from display function...")
# display()

# # function with and without return type and arguments
# def display():
#     print("Without args and without return")
# display()

# def add():
#     a=10
#     b=40
#     print(a+b)
# add()

# def add(a,b):
#     print(a+b)
# add(3,4)

# def sub():
#     a=5
#     b=3
#     return  a-b
# print(sub())

# both 
# def add(a,b):
#     return a+b
# print(add(2,4))

# def add(a,b):
#     return a+b
# print(add(2,4))


# def add(a,b):
#     return a+b
# print(add(int(input("Enter the value of a:")),int(input("Enter the value of b"))))


# POSITIONAL ARGUMENT 
# def add(a,b):
#     print(a+b)
# add(1,2)


# ARBITRARY ARGUMENTS
# def details(*person):
#     print(person)
# details("Anu",23,"Kerala","Btech")

# # # KEYWORD ARGUMENTS
# def factorial():
#     n=5
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# factorial()

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# factorial(4)

# def factorial():
#     n=5
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# print(factorial())

# def factorial(n):
#     # n=5
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# print(factorial(4))

# def person(name,age,state="Kerala"):
#     print("Name:",name)
#     print("Age:",age)
#     print("State:",state)
# person("Abhi",34)


# def add(a,b,c,d=0,e=0):
#     print(a+b+c+d+e)
# add(1,2,3,4,2)

def disp():
    pass
disp()

def factorial(n):
    if n==0:   #base case
        return 1
    else:
        return n*factorial(n-1)  #recursive case
    
print(factorial(5))

