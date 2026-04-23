# s=set()
# print(type(s))

# # list,set,dictionary cannot be used inside set
# s={2,3,4,5,6,True,1+3j,"a",(1,2),{6:7}}
# print(s)

# # using add() with numbers
# num={10,20,30}
# num=set()
# num.add(40)
# num.add(20)
# print(num)

# #  using update() with numbers
# nums={1,2,3}
# nums.update([4,5,(11,22),11])
# nums.update((6,7,8))
# nums.update({9,10})
# # nums.update(19,100)
# nums.update('hello','world')
# print(nums)

# # example with remove()
# nums={1,2,3,4}
# nums.remove(2)
# # nums.remove(10)
# nums.discard(4)
# nums.discard(16)
# print(nums)

# s={2,3,4}
# print(26 in s)

# PRINT UNIQUE CHARACTERS

# s='I have a cat'
# u=set(s)
# print('Length of unique char:',len(u))
# print('Unique char:',u)
#  PRINT REPEATING CHARACTERS
# r=list(s)
# print(r)
# for i in u:
    # r.remove(i)
# print(r)
# print('Repeating chars:',set(r))

# a={1,2,3,4,5}
# b={4,5,6,7,8}
# print(a|b)
# print(a&b)
# print(a-b)
# print(b-a)
# print(a^b)


# tot_st={'anu','arun','rahul','abhi','appu','raj','kiran','bhama','aparna'}
# st_placed={'rahul','bhama','aparna','arun'}

# st_notplaced=tot_st-st_placed
# st_notplaced=tot_st^st_placed
# print(st_notplaced)
# print(len(st_notplaced))

# UPDATE METHODS
# A={1,2,3}
# B={3,4,5}
# A|=B
# print(A)
# print(B)

# A={1,2,3,4}
# B={3,4,5,6}
# A&=B
# print(A)

# A={1,2,3,4,5}
# B={3,4,6}
# A-=B
# B-=A
# print(A)
# print(B)

# A={1,2,3}
# B={3,4,5}
# A^=B
# print(A)

A={1,2,3}
B={4,5,6}
C={3,4,5}

print(A.isdisjoint(B))
print(A.isdisjoint(C))

A={1,2}
B={1,2,3,4}

print(A.issubset(B))
print(B.issubset(A))

A={1,2,3,4}
B={2,3}
print(A.issuperset(B))
print(B.issuperset(A))
