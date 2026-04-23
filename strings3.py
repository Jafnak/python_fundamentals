print("----STRINGS----")
print()
# print("Hello"+" World")
# print("a"*3)
# print("p" in "python")
# print("b" in "python")

#Indexing 

# string,list,tuple only we use indexing

 #It is the process of providing sub address for the elements in a collection
    # there are 2 types of indexing
    # 1.positive indexing
    # 2.negative indexing
    # In positive indexing value starting from 0 and end at the length of the collection-1 value
    # In negative indexing value starts from -1 and ends at the -(len(collection))

#  0 1 2 3 4
#  h e l l o
# -5 -4 -3 -2 -1

# s="goodmorning"
# print(s[3])
# print(s[-3])

# l=[6,4,7,8,5,3,2,1]
# print(l[1])
# print(l[-3])

# t=(6,4,3,2,7,6,8,7,6)
# print(t[1])
# print(t[-5])

# slicing is the process of extracting a part of a collection
#varname[SI:EI:step]

# s="iam a woman"
# s1="goodmorning"
# print(s[6:12])
# print(s[6:])
# print(s[0:4])
# print(s[:4])
# print(s[:])
# print(s1[0:7:2])
# print(s1[-7:])
# print(s1[::-1])
# print(s1[::2])
# print(s1[1::2])

# l=[2,4,6,8,10]
# print(l[2:5])

# t=(10,20,30,40,50,60)
# print(t[1:4])

# s=input("Enter a string:")
# if s==s[::-1]:
#     print(s,"is palindrome")
# else:
#     print(s," is not a palindrome")

#STRING IN-BUILT METHODS

# .title()= Converts every word's first letter to uppercase
# text="i love programming" 
# print(text.title()) 
# print(text)

# .istitle()=Checks if a string is already in title case(every word start with capital letter)
# text1 = "Python Is Fun"
# text2 = "python Is fun"

# print(text1.istitle())
# print(text2.istitle())

# .capitalize()=Makes only the first letter of the string uppercase

# text="hello world"
# print(text.capitalize())

# s='python programming language'
# print(s.startswith('p'))
# print(s.startswith('r',8,26))
# print(s.startswith('t',2,5))

# print(s.endswith('o',2,5))
# print(s.endswith('e'))

# s='PYTHON'
# print(s.lower())
# st='python'
# print(st.islower())
# print(st.upper())
# print(st.isupper())
# print(s.isupper())
# print(s.casefold())

# s='pyTHon PRogryamminG'
# # 
# print(s.rfind('y'))
# print(s.rfind('z'))
# print(s.rfind('o'))
# print(s.rfind('o',2,7))

# print(s.index('y'))
# # print(s.index('z')) 
# print(s.rindex('o'))
# print(s.rindex('o',7,11))

# s='abcd123'
# s1="abc123@#"
# print(s.isalpha())
# print(s.isalnum())
# print(s1.isalnum())

# n="122"
# print(n.isdecimal()) #base `10` coming number or not like 0-9 included or not 1.2 -->here `.` is a special character
# print(n.isdigit()) # power also checking,0-9 +some special char like superscript
# print(n.isnumeric()) #accept all numeric chars

# print('a'.isidentifier())
# print('a2'.isidentifier())
# print('1a'.isidentifier())
# print('a$'.isidentifier())
# print('a_1'.isidentifier())

# print('hello'.ljust(6))  width adjustment
# print('hi'.ljust(5,'$'))
# print('hello'.rjust(6))
# print('hi'.rjust(5,'$'))

# print('   hello   '.lstrip())
# print('#$hello$$'.lstrip('#'))
# print('$$hello$$'.rstrip('$'))
# print('    hello    '.rstrip())

# s="Hello World"
# print(s.replace('World',"python"))

# a='apple apple orange'
# print(a.replace('apple','grapes',1)) #first apple replaced

# print('12'.zfill(5))  #width adjustment
# print('-12'.zfill(5))  #  `-` is also taken as a character so 2 zeros to fill into 5

# print('aabcdede'.count('a'))

# s=['python','programming','language']
# print(' $'.join(s))
# s='jafna'
# print(len(s))
# a='abcdecfgchijk'
# print(a.rsplit('c',1))
# print(a.split('c',1))

# name=input("Enter your name:")
# # print(f'My name is {name}')
# # print('my name is',name) 
# print('Name:{},Age:{}'.format(23,'arun'))
# print('Name:{name},Age:{age}'.format(age=23,name='arun'))


# Escape sequence

print('hello \nworld')
print("it's")
print('it\'s beautiful')
print("the book name is \"wings of fire\"")
print("hello\tgoodmorning")
print("hello\bgoodmorning")
print("C:\\Users\\VIVI\\Drive")