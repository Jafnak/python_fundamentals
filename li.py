# l=[1,3,5,7]
# print(l[2])
# l[2]=8
# l.append(11)
# print(l)
# # append()-Add an item to the end of the list

# words=["hello","good"]
# print(words[1])
# words[1]="hai" 
# print(words)
# words.append("morning")
# # print(words)


# extend()-Adds multiple items to the list
# a=[1,2]
# b=[3,4]
# a.extend([4,6])
# a.extend((1,7))
# a.extend("hello")
# a.extend(b)
# print(a)

# insert ()-Insert an item at a specific part of the list
# fruits=["apple","banana"]
# fruits.insert(0,"orange")
# print(fruits)

# # remove()-removes the first occurence of an item
# alpha=["a","b","c","d","b"]
# alpha.remove("b")
# print(alpha)


# pop()-Removes the elements from the last index 
# numbers=[10,20,30,40]
# numbers.pop(2)
# print(numbers)

# clear()-Removes all items(makes list empty)
# numbers=[1,2,3]
# numbers.clear()
# print(numbers)

# sort()-Sorts the list(ascending by default) 
# nums=[3,6,2,1,5,4]
# alpha=['a','d','e','b','A','D','C']
# alpha.sort()
# print(alpha)
# nums.sort()
# print(nums)

# # reverse-reversing the list 
# numbers = [10,40,80,40,50]
# numbers=[1,5,2,3,4]
# numbers.reverse()
# print(numbers)

# sort reverse()-sort in descending order 
# nums=[1,4,3,2]
# nums.sort(reverse=True)
# print(nums)

# a=[7,8]
# b=a
# b=a.copy()
# b[0]=5
# print(a)
# print(b)

# a=[2,5]
# b=[4,8]
# print(a+b)
# a.extend(b)
# print(a)

# Delete an element by index 
# numbers=[10,20,30,40]
# numbers.clear()
# del numbers 
# del numbers[2] 
# print(numbers) 

# a=[2,4,6,3,5]
# for i in range(len(a)):
# #     # print(i)
#     print(a[i])

# sum=0
# for i in a:
#     sum+=i
# print(sum)

# sum=0
# for i in range(len(a)):
#     sum+=a[i]
# print(sum)

# for loop enumerate
# a=[6,7,8,9]
# for index,i in enumerate(a):
#     print(index,i)

#list comprehension
#it is a short and powerful way to create collections in a single line of code

#wap to create a list containning 1 to 10 integer by using list comprehension
# print([i for i in range(1,11)])

#wap to print the even number
# print([i for i in range(1,11) if i%2==0]) 
# print([i for i in range(2,10,2)]) 

# to print square if the number is even else cube 
# print([i**2 if i%2==0 else i**3 for i in range(1,10)])

# print values in even index and print square of values in odd index 
# a=[1,2,3,4,5,6,6]
# even index-->0,2,4,6..=1,3,5,6
# odd-->1,3,5,7..=2,4,6
# [1,4,3,16,5,36,6]
# print([a[i] if i%2==0 else a[i]**2 for i in range(len(a))])

# [(1,2) , (1,3),(1,4),(2,2),(2,3),(2,4),(3,2),(3,3),(3,4)]
# print([(i,j) for i in range(1,4) for j in range(2,5)])

# creating a list contain only multiple of 5 in the range of 1 to 20 
# create a list containing elements which are multiples of both 2 and 3 in the range of 1 to 30 
# create a list contain elements which are multiples of either 2 or 5 in the range of 1 to 20 

# index()-Returns the index of the first occurence )
# li=[1,2,3,2]
# print(li.index(2))

# # count()-> returns number of times an item appears 
# numbers = [1,2,2,3,2]
# print(numbers.count(2))

# a=[1,22,77,8,3]
# print(min(a))
# print(max(a))
