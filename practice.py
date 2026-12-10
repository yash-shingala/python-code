# num=int(input("enter a number:"))

# for i in range(num):
#     for j in range(num):
#         if j%2==0:
#             print(0,end="")
#         else:
#             print(1,end="")
#     print()




# def make_counter():
#     count=0
#     def increment():
#         nonlocal count
#         count+=1
#         return count
#     return increment
# counter=make_counter()
# # print(make_counter()())
# # print(make_counter()())
# # print(make_counter()())
# print(counter())
# print(counter())
# print(counter())

# def show(n):
#     if n==0:
#         print("end")
#         return
#     print("start",n)
#     print(show(n-1))
#     print("back",n)
# print(show(2))

  


# def digit_sum(n):
#     if n < 10:
#         return n
#     return n % 10 + digit_sum(n // 10)
# print(digit_sum(472))



# word=["banana","kiwi","fig","app"]
# result=sorted(word,key=lambda wor:len(wor),reverse=True)
# print(result)


# numbers = [23, 15, 42, 31, 18]
# result = sorted(numbers, key=lambda n: n % 10,reverse=True)
# print(result)


# numbers = [10, 30, 20]

# numbers.remove(20)

# print(numbers)
# [10, 30, 20]

# numbers = [10, 20, 30]

# result=numbers.remove(20)
# print(result)
# print(numbers)
# [10, 20, 30, 40]
# [10, 30, 40]

# letters=["a","b","c"]
# str="fssrdr"
# print(str[-4:-1])





# for i in range(len(marks)):
#     total=0
#     for j in range(len(marks[0])):
#          total+=marks[i][j]
#     average=total/len(marks[0])
#     print(i+1,":",average)



# for i in range(len(marks)):
#     total=0
#     for j in range(len(marks[0])):
#          total+=marks[j][i]
#     average=total/len(marks[0])
#     print(i+1,":",average)

# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]

# for i in range(len(marks)):
#     if i%2==1:
#          for k in range(len(marks[0])-1,-1,-1):
#             print(marks[k][i])
#     else:
#         for j in range(len(marks[0])):
#             print(marks[j][i])




# matrix= [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# n = len(matrix)
# top = 0
# bottom = n - 1
# left = 0
# right = n - 1



# while top <= bottom and left <= right:

#     #  Left to Right
#     for i in range(left, right + 1):
#         print(matrix[top][i])

#     top = top + 1

#     #  Top to Bottom
#     for j in range(top, bottom + 1):
#         print(matrix[j][right]) 

#     right = right - 1

#     #  Right to Left
#     for k in range(right, left - 1, -1):
#         print(matrix[bottom][k]) 

#     bottom = bottom - 1

#     # left to right
#     for l in range(bottom, top-1, -1):
#         print(matrix[l][left])    
#     left+=1
    

# def fun(first,*second,third):
#     print(first,second,third)
# fun=(10,20,[30,40],50,60)
# fun[2][0]=20
# print(fun)
# print(fun.count(20))
# print(fun[2].count(20))
# # fun[2].append(40)
# fun.append(40)
# print(fun)


# colors = {"red", "blue", "green"}
# print(colors)


# fruits = {"apple", "pear"}
# fruits.add("mango")
# fruits.add("apple")
# print(fruits)  # Contains apple, pear, and mango
# fruits.update("bear")
# print(fruits)


# numbers = {10, 20, 30,"bear"}

# numbers.remove("bear")
# numbers.discard(99)  # No error, even though 99 is missing
# numbers.pop()
# numbers.clear()
# numbers.update("bear")
# print(numbers)       # {10, 30} (order may vary)

# num=int(input("enter a number:"))
# count=1
# for i in range(3,num,2):
#     flag=True
#     if  i==3:
#         count+=1
#         print("no.:",i)
#         continue
#     else:
#         for j in range(2,int(i**0.5)+1):
#             if i%j==0:
#                 flag=False
#                 break
#     if flag==True:
#         count+=1
#         print("no.:",i)
# print("count:",count)





# student = {True: 21, "city": "Pune"}
# print(student[1])
# print(student[True])
# print(student["True"])
# print(student.get(True))
# print(student["True"])
# print(student.get("True"))
# print(student)


# clash_dict = {
#     True: "integer one",
#     1: "boolean true"7
# }

# print(clash_dict) 
# # Output: {1: 'boolean true'}


student = {"name": "Mina", "age": 21, "city": "Pune",1:"one","1":"zero"}
# student["age"] = 22
# student[1] = "ones"
# student["1"] = 22
# student.update({"age": 23, "course": "Python","course":["html",{"marks":92}]})
# student.update({"age": 23, "course": "Python"})
# student["email"] = "mina@example.com"
# age = student.pop("age")
# del student["city"]
# print(age)
# print(student)

# for key in student:
#     print(key)
# for value in student.values():
#     print(value)

# for key, value in student.items():
#     print(key, value)
# print(1 in student)                  # True: checks keys
# print(21 in student.values())          # True: checks values