from math import sqrt

# lets modify print function
print("Dipit", end=' ')
print("Saha")

print(sqrt(10))
print(3//2)
#loop
for i in range(0,10,2):
    print(i)

print("lists->")

#list
fruits = ['asajisa','cdcdcd', 'ss']
fruits.append('newone')
fruits.insert(0,'mango')
for temp in range(len(fruits)):
    print(f"the name is {fruits[temp]}")

print()

fruits.remove('ss')
for temp in range(len(fruits)):
    print(f"the name is {fruits[temp]}")

#dictionary
print("dictionary")
dict = { 
        "a":20, "b": 30
        }

print(dict.keys())

dict["c"] = 34
print(dict.values())

# vari len argument
print("var argyment taking ->")
def printinfo( arg1, *temp):
    print("this is ", arg1)
    for tt  in temp:
        print(tt)

printinfo('dipit', 1,2,3,4)

printinfo('mahdi', 1,2)

# return multiple variables

def ret_multi():
    str = "multiple values are retuning"
    temp ="done"
    return str, temp

a, b =ret_multi()
print(a); print(b)