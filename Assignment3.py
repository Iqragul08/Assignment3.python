#!/usr/bin/env python
# coding: utf-8

# **ASSIGNMENT#3**

# *1: Calculator (Addition, Subtraction, Multiplication, Division & Power)*

# In[5]:


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division: Cannot divide by zero")

print("Power:", num1 ** num2)


# *2: Check Numeric Value in List Using For Loop*

# In[7]:


items = ["pen", "books", 10, "registers" , "26"]

found = False

for item in items:
    if isinstance(item, (int, float)):
        found = True
        break

if found:
    print("List contains  numeric values")
else:
    print("No numeric value found")


# *3: Add Key to a Dictionary*

# In[10]:


MyDict = {"name": "iraGul", "age": 23}

MyDict["city"] = "charsada"

print(MyDict)


# *4: Sum All Numeric Items in Dictionary*

# In[12]:


MyDict = {"a": 10, "b": 20, "c": "hello", "d": 30}

total = 0

for value in MyDict.values():
    if isinstance(value, (int, float)):
        total += value

print("Sum:", total)


# *5: Identify Duplicate Values in List*

# In[13]:


MyList = [1, 2,5, 3, 2,3, 8, 4, 5, 1]

duplicates = []

for item in MyList:
    if MyList.count(item) > 1 and item not in duplicates:
        duplicates.append(item)

print("Duplicate values:", duplicates)


# *6: Check if a Given Key Already Exists in  Dictionary*

# In[14]:


MyDict = {"name": "iraGul", "age": 23 , "city": "charsada"}

key = input("Enter key to check: ")

if key in MyDict:
    print("Key exists")
else:
    print("Key does not exist")


# In[ ]:




