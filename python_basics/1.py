# take input and want to fix datatype 
#a= int( input("Enter a number: ") )
a = 12912
print(a)
print(type(a))

# write multiple statements in single lines? Use semicolon then
print("a"); print("b"); print("c")

# lets customize the end of print statement
print("Hello", end="----")
print("World")

# Slicing in List
arr = [10,20,30,40,50]  # indexing starts from 0
print(""); print("Slicing")
print(arr[1:3])  # [from this index : before this index]
print(arr[:-1])  

print("Length of array:", len(arr))
for i in range(0, 5):       # range is the powerful function
    print(arr[i], end=" ")


# String
str = "Hello World"
print("double string:", str* 2) # repeat string 2 times


# Dictionary : Key-value pairs
dict = { "name": "John",
         "age": 25}
print(dict["name"])

print(dict.keys())  # print keys only

print(dict.values())    # print values

# Dictionary are like maps
d = {}
d["cse"] = "102"
print(d["cse"])

# others
num = 3//2
print("num in float",num)

num = 3/2
print("num in decimal ",num)

# Exponentiation
num = 3**2
print("exponential",num)

# function
def fun(name):
   print(name, "is good")
   # you can return more than one value too

def fun2():
    pass   # do nothing in this function

fun("dipit")
fun2()

# lets comment out multiple lines..Use 3 double quotes
"""
print("a")
print("a")
print("a")
print("a")
"""