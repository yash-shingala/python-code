
# # 1. 
# numbers = (10, 20, 30, 40, 50)
# print(numbers)


# # 2.
# person = ("Yash", 19, "Kalol")
# print(person[0])  # Name
# print(person[1])  # Age
# print(person[2])  # City


# # 3. 
# fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes", "Kiwi")
# print(fruits[0])   # First
# print(fruits[2])   # Third
# print(fruits[-1])  # Last


# # 4. 
# numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# print(numbers[2:7])


# # 5.
# numbers = (10, 20, 30, 40, 50)
# print(numbers[::-1])


# # 6.
# tuple1 = (1, 2, 3)
# tuple2 = (4, 5, 6)
# result = tuple1 + tuple2
# print(result)


# # 7.
# numbers = (1, 2, 3)
# print(numbers * 3)


# # 8.
# numbers = (10, 20, 30, 40, 50)
# if 50 in numbers:
#     print("50 exists")
# else:
#     print("50 does not exist")


# # 9. 
# numbers = (10, 20, 10, 30, 10, 40)
# print(numbers.count(10))


# # 10. 
# numbers = (15, 25, 10, 40, 30)
# print("Smallest:", min(numbers))
# print("Largest:", max(numbers))
# print("Total:", sum(numbers))


# # 11. 
# fruits = ("Apple", "Banana", "Mango", "Orange")
# for fruit in fruits:
#     print(fruit)


# # 12.
# single = (50,)
# print(single)
# print(type(single))


# # 13. 
# numbers = (10, 20, 30)
# numbers[0] = 100  # TypeError

# # Explanation:
# # Tuples are immutable, so their elements cannot be changed.


# # 14.
# student = ("Yash", 19, 85)
# name, age, marks = student
# print("Name:", name)
# print("Age:", age)
# print("Marks:", marks)


# # 15. 
# a = 10
# b = 20
# a, b = b, a
# print("a =", a)
# print("b =", b)
