# # Q1. 
# name = input("Enter name: ")
# age = int(input("Enter age: "))
# student = {"name": name, "age": age}
# print(student)


# # Q2. 
# student = {'name': 'Ravi', 'city': 'Pune'}
# key = input("Enter key: ")
# print(student[key])


# # Q3.
# product = {'item': 'pen', 'price': 10}
# product['price'] = 15
# print(product)


# # Q4. 
# student = {'name': 'Mina'}
# student['course'] = 'Python'
# print(student)


# # Q5. 
# colors = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# del colors['green']
# print(colors)


# Q6.
# marks = {'Math': 90, 'Science': 85, 'English': 88}
# for subject in marks:
#     print(subject, marks[subject])


# Q7. 
# student = {'name': 'Arun', 'age': 20}
# key = input("Enter key: ")
# if key in student:
#     print(student[key])
# else:
#     print("Unknown")


# # Q8.
# items = {'book': 120, 'pen': 15, 'bag': 500}
# total = 0
# for item in items:
#     total = total + items[item]
# print(total)


# # Q9. 
# d1 = {'a': 1, 'b': 2}
# d2 = {'b': 5, 'c': 3}

# d1.update(d2)
# print(d1)








# # Q10. Count word frequency
# words = "apple pear apple mango pear apple".split()
# count = {}

# for word in words:
#     if word in count:
#         count[word] += 1
#     else:
#         count[word] = 1

# print(count)


# # Q11. Find student with highest marks
# marks = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# highest = -1
# name = ""

# for student in marks:
#     if marks[student] > highest:
#         highest = marks[student]
#         name = student

# print(name, highest)


# # Q12. Access nested dictionary
# students = {
#     'Asha': {'Math': 90, 'Science': 85},
#     'Ravi': {'Math': 78, 'Science': 92}
# }

# name = input("Enter student: ")
# subject = input("Enter subject: ")

# print(students[name][subject])


# # Q13. Reverse dictionary
# students = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# new_dict = {}

# for name in students:
#     id = students[name]
#     new_dict[id] = name

# print(new_dict)


# # Q14. Products above minimum price
# products = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# minimum = 60

# for product in sorted(products):
#     if products[product] >= minimum:
#         print(product)


# # Q15. Employees and departments
# departments = {
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
# }

# employees = {}

# for department in departments:
#     for employee in departments[department]:
#         if employee not in employees:
#             employees[employee] = []
#         employees[employee].append(department)

# for employee in sorted(employees):
#     print(employee + ": " + ", ".join(employees[employee]))



# dicts={}
# str=input("enetr a name:")
# while True:
#     if(str in dicts):
#         dicts[str]+=1
#     else:
#         dicts[str]=1
    
#     print(dicts)
#     stop=input("Do you want to stop(y/n):")
#     if(stop=="y"):
#         break
#     str=input("enetr a name:")


# set1={"hhi","hello","nice",1.05,"1"}
# for key in set1:
#     print(key)


# str=input("enetr a name")
# dicts={}
# for i in str:
#     if(i in dicts):
#         dicts[i]+=1
#     else:
#         dicts[i]=1
# print(dicts)


# a=input("enetr a anagram:")
# b=input("enetr a anagram:")
# flag=True
# for i in a:
#     count=0
#     for k in a:
#         if(i==k):
#             count+=1
#     counts=0
#     for j in b:
#         if(i==j):
#             counts+=1
#     if(count!=counts):
#         flag=False

# if(flag):
#     print("they are anagram")
# else:
#     print("they are not anagram")
     