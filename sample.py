# print("hello")
# a=10
# print(a)
# print(type(a))
# # import keyword
# # print(keyword.kwlist)


# #  NUMERIC DATATYPE
# b=1.2
# print(b)
# print(type(b))

# c=3+5j
# print(c)
# print(type(c))

# d=True
# print(d)
# print(type(d))

# # COLLECTION DATATYPE

# e="python"
# print(e)
# print(type(e))

# b=[5,2,4,"a",1.2,5]
# print(b)
# print(type(b))

# f=(1,2,"a",4,5)
# print(f)
# print(type(f))

# g={1,2,3,4,5}
# print(g)
# print(type(g))

# h={"name":"Ammu",1:2,"a":1}
# print(h)
# print(type(h))

# typecasting

# a=float(10)
# print(a)
# print(type(a))

# a=complex(10)
# print(a)
# print(type(a))

# a=bool(0)
# print(a)
# print(type(a))

# a=str(20)
# print(a)
# print(type(a))

# a=list(10)
# print(a)
# print(type(a))

# l=tuple([1,3,5,7])
# print(l)
# print(type(l))

# a=1
# b=2
# print("Sum:",a+b)

# x=4
# y=5
# sum=x+y
# print("Result:",sum)

# a=int(input("Enter first number"))
# b=int(input("Enter second number"))
# print(a !=b)
# print(a<=b)

# a=5
# a+=12
# print(a)

# print(20>10 and 5>2)
# print(20<10 or 20<100)
# print(not(4>1))

# a=[1,3,4,5,6]
# print(3 in a)
# print(10  not in a)

# t=(4,5,2,1)
# print(5 in t)
# print(6 not in t)

# a=(1,2,3)
# b=(1,2,3)
# print(a is b)

# a={1,2,3}
# b={1,2,3}
# print(a is b)

# num=int(input("Enter a number:"))
# if num%2==0:
#     print(num," is even")
# else:
#     print(num," is odd")

# num1=int(input("Enter a number:"))
# if num1>0:
#     print(num1," is positive num")
# elif num1==0:
#     print(num1," is zero")
# else:
#     print(num1, " is negative num")

# mark=int(input("Enter your mark"))
# if mark>90:
#     print("A+")
# elif mark>80:
#     print("A")
# elif mark>70:
#     print("B+")
# elif mark>60:
#     print("B")
# else:
#     print("FAILED")
# check whether a letter is vowel or not

# char=input("Enter your character:")
# if char in "AEIOUaeiou":
    # print(char,"is vowel")
# else:
    # print(char," is not a vowel")

# check whether a char is upper/lower/digit/special char 

# char=input("Enter your character:")
# if "A"<=char<="Z":
#     print("Upper Case")
# elif "a"<=char<="z":
#     print("Lower case")
# elif "0"<=char<="9":
#     print("Digit")
# else:
#     print("Special character")


# check whether a number is a multiple of 5 or 3 or both 

# num = int(input("Enter a number"))
# if num%5==0 and num%3==0:
#     print(num, "is multiple of 5 and 3")
# elif num%3==0:
#     print(num, " is multiple of 3")
# elif num%5==0 :
#     print(num," is multiple of  5 ")
# else:
#     print(num," is not a multiple of 3 or 5")

# nested if 

# n=int(input("Enter a number"))
# if n%2==0:
#     if n%5==0:
#         print(n ,"is multiple of both 2 and 5")
#     else:
#         print(n," is multiple of 2 only")
# else:
#     print(n," is not a multiple of 2")

username="abc"
password="abc123@"

# user=input("Enter a username:")
# if user==username:
#     password1=input("Enter your password:")
#     if password==password1:
#         print("Login Successful...")
#     else:
#         print("Incorrect password")
# else:
#     print("Username not found")

# while loop 

# FACTORIAL

# n=int(input("Enter your number:"))
# i=1
# fact=1
# while i<=n:
#     fact=fact*i
#     i+=1
# print("Factorial of",n,"is:",fact)

# SUM OF NUMBERS-first 5
# i=1
# sum=0
# while i<=5:
#     sum+=i
#     i+=1
# print("Sum of first 5 is:",sum)


#SUM OF N NATURAL NUMBERS

# n= int(input("Enter a number:"))
# i=1
# sum=0
# while i<=n:
#     sum+=i
#     i+=1
# print("Sum of first ",n," is:",sum)

# BREAK Eg 
# i=1
# while i<=5:
#     if i==3:
#         break
#     print(i)
#     i+=1

# CONTINUE Eg 
# i=0
# while i<5:
#     i+=1
#     if i==3:
#         continue
#     print(i)

# PASS Eg 
# while i<5: 
    # pass  #no error can continue without error
#  PRIME OR NOT  
# n = int(input("Enter the number:"))
# i=2
# while i<n:
#     if n%i==0:
#         print(n," is not a prime number")
#         break
#     i+=1
# else:
#     print(n," is a prime number")

# x+ve y+ve---> first quadrant
# x-ve y+ve --> second quadrant
# x-ve y-ve ---> third quadrant
# x+ve y-ve --->forth quadrant

# num1 = int(input("Enter first number:"))
# num2 = int(input("Enter second number:"))
# if num1!=0 and num2!=0:
#     if num1>0:
#         if num2>0:
#             print(num1," ",num2," are in first quadrant")
#         else:
#             print(num1," ",num2," are in forth quadrant")
#     else:
#         if num2>0:
#             print(num1," ",num2," are in second quadrant")
#         else:
#             print(num1," ",num2," are in third quadrant")
# else:
#     print("Type a nonzero value!...")

# # REVERSE OF A NUMBER 
# n = int(input("Enter a number to reverse:"))
# rev=0 #657
# while n>0:
#     ld=n%10 #7 5
#     rev=rev*10+ld #0*10+7 75
#     n=n//10 #65 
# print("Reversed number is:",rev)

# PALINDROME 
# n = int(input("Enter a number :"))
# temp=n
# rev=0 #657
# while n>0:
#     ld=n%10 #7 5
#     rev=rev*10+ld #0*10+7 75
#     n=n//10 #65 
# if rev==temp:
#     print("palindrome")
# else:
#     print("Not a palindrome")

# ARMSTRONG NUMBER
# n=int(input("Enter the number:"))
# temp=n #153  370 371
# s=0
# power=len(str(n)) #3
# while n>0: 
#     ld=n%10 
#     s=s+(ld**power)
#     n=n//10
# if s==temp:
#     print("Armstrong number")
# else:
#     print("Not an armstrong number")

# range(starting value,ending value,step value)

# for i in range(1,11,3):
#     print(i,end=" ")


# even numbers
# for i in range(2,11,2):
#     print(i)

# # odd
# print("Odd:")
# for i in range(1,11,2):
#     print(i,end=" ")

# for i in range(1,11):
#     if i%2==0:
#         print(i)
# for i in range(1,11):
#     if i%2!=0: #i%2==1
#         print(i)

# sum of first 5 natural numbers using for loop 
# s=0
# for i in range(1,6):
#     s+=i
# print(s)

# sum of n natural nbumbers 
# s=0
# n= int(input ("enter a number"))
# for i in range(1,n+1):
#     s+=i
# print(s)

# FACTORIAL USING LOOP

# n=int(input("Enter a number"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)

#MULTIPLICATION TABLE USING FOR LOOP
# n=int(input("Enter a number:"))
# for i in range(1,11):
#     print(n,"*",i,"=",n*i)

# l=[2,3,4,5,6]
# for i in l:
#     print(i)

# t=(4,5,6)
# for i in t:
#     print(i)

# s="python"
# for i in s:
#     print(i,end="")

# d={"name":"anu","age":23}
# for i in d:
#     print(i)


#sum of list elements
# a=[3,5,2]
# s=0
# for i in a:
#     s+=i
# print(s)

# string reverse

# s="python"
s=input("Enter a string")
rev=""
for i in s:
    rev=i+rev
if rev==s:
    print("palindrome")
else:
    print("not a palindrome")

#rev=rev+i --->rev+" "
# rev=rev+i ---->" "+p
# rev=rev+i ----->py

# rev=i+rev----->p+""
# rev=i+rev ----->yp
# rev=i+rev----->typ