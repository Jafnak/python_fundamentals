# # packing 
# t=("red","blue","green")
# print(t)

# # unpacking 
# num=(1,2,3,4,5,6)
# print(num)
# (a,b,c,d,e,f)=num
# print(a)
# print(b)
# print(c)
# print(d)
# print(e)

# using * operator 
# num=(1,2,3,4,5,6,7,8,9)
# (a,*b,c)=num
# print(a)
# print(b)
# print(c)

# t=(1,2,4,6)
# print(t[0])
# del t
# print(t)

# numbers=(1,2,3,4,5)
# # loop through tuple directly
# for i in numbers:
#     print(i)

# for i in range(len(numbers)):
#     print(numbers[i])

# tuple1=(1,2,3)
# tuple2=(4,5,6)
# tuple3=(7,8,9)

# #  Joining tuples
# result=tuple1+tuple2+tuple3
# print(result)

# numbers=(1,2,3)
# # repeating the tuple 3 tinmes
# result=numbers*3
# print(result)

# numbers=(1,2,3,2,4,2,5)
# print(numbers.count(2))

# numbers=(10,20,30,40,50,30)
# print(numbers.index(30))
# print(max(numbers))
# print(min(numbers))

# a=(5,4,3)
# b=list(a)
# b[1]=12
# # print(b)
# c=tuple(b)
# print(c)

# swapping using temp 
# a=10
# b=20
# temp=a
# a=b
# b=temp
# print(a)
# print(b)

# swapping without temp
a=5
b=10
a,b=b,a
print("a:",a)
# print("b:",b)
l=[1]
print(l)
print(type(l))

