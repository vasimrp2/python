# fruit = ("Apple","Banana","Mango","Apple","Grapes","Apple")
# print(fruit)
# print(fruit.count("Apple"))  # return 3
# print(fruit.count("apple"))  # return 0 becoz count taken case sensative name.
# print(fruit[3]) # take whose index is 3
# print(fruit[0:2]) # take only items between index 0 and 2
# print(fruit[1:]) # take all from index 1

# ## index method
# search = fruit.index("Apple") # it return index of first find occurance
# print(search)
# search1 = fruit.index("Apple",1) # it start to search from index 1 to find matched record and return its index
# print(search1)


# #implicit tuple
# arr = "a","b","c","d"
# print(arr)
# print(arr[2])
# print(arr[0:3])
# print(arr[1:3])

# # nested tuple
# arr1 = (("vasim","36"),("Wajid","35"),("Azim","33"))
# print(arr1)
# print(arr1[0])
# print(f"{arr1[0][0]} - {arr1[0][1]}")
# print(f"{arr1[2][0]} - {arr1[2][1]}")

numbers = (10,20,50,66,57,89,1)
print(numbers)
print(f"Max number:{max(numbers)}")
print(f"Min number:{min(numbers)}") 
print(f"Lenght:{len(numbers)}")

n1 = [1,2,3,4,5,5,6]
print(tuple(n1)) # list to tuple convert 

str = "Hello"
print(tuple(str)) # string to tuple 

colors = {"red","green","blue"}
print(tuple(colors)) # set to tuple 

r = range(5)
print(tuple(r)) # range to tuple
