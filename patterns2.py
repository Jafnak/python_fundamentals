#April 9

#pattern

# * * * *
# * * * *
# * * * *
# * * * *

# rows=i
# column=j

# print()  ---> print("/n") 

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i>=j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i<=j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j==n+1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j >=n+1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# HOLLOW PYRAMID  -ullil no star
# row=n 
# col=n*2-1
# row=3
# col=6-1=5

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if i+j==n+1 or j-i==n-1 or i==n:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if i+j>=n+1 and j-i<=n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(n,0,-1):
#     for j in range(1,n*2):
#         if i+j>=n+1 and j-i<=n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# FLOYD'S TRIANGLE 
# n=int(input("Enter the row:"))
# a=1
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i>=j:
#             print(a,end=" ")
#             a+=1
#         else:
#             print(" ",end=" ")
#     print()

# n=int(input("Enter the row:"))
# for i in range(1,n+1):
#     a=1
#     for j in range(1,n+1):
#         if i>=j:
#             print(a,end=" ")
#             a+=1
#         else:
#             print(" ",end=" ")
#     print()

# # FIBONOCCI 
# n=int(input("Enter your limit: "))
# a=0
# b=1
# for i in range(1,n+1):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c

s="agjkdioughjs"
for i in s:
    if i in "aeiouAEIOU":
        print(i)

a=[1,2,3,"a","b",5.3,True,4,5]
for i in a:
    if type(i)==int:
        print(i)
s="hello"
s="world"
print(s)
    








