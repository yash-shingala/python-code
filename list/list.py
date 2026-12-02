# # 1. 
# numbers = [10, 20, 30, 40, 50]
# print(numbers[0])
# print(numbers[-1])


# # 2.
# names = ["Amit", "Rahul", "rahul", "Neha", "raj"]
# names[1] = "Karan"
# print(names)


# # 3. 
# numbers = [10, 20, 30, 40, 50]
# for num in numbers:
#     print(num)


# # 4. 
# numbers = [10, 20, 30]
# numbers.append(40)
# print(numbers)
# numbers.insert(1, 15)
# print(numbers)
# numbers.extend([50, 60])
# print(numbers)


# # 5.
# numbers = [10, 20, 30, 40, 50]
# numbers.remove(30)
# print(numbers)
# numbers.pop()
# print(numbers)


# # 6. 
# numbers = [10, 20, 30, 40, 50]
# if 30 in numbers:
#     print("Value exist")
# else:
#     print("Value doesn't exist")


# # 7.
# num= [10, 20, 30, 40, 50]
# print(len(num))


# # 8.
# numbe = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbe[:5])


# # 9. 
# numb = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numb[::2])


# # 10.
# number = [10, 20, 30, 40, 50]
# reversed = numbers[::-1]
# print(reversed)
# print(number)


# # 11.
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print(matrix[1][1])


# # 12.
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
#     for element in row:
#         print(element, end=" ")
#     print()


# # 13.
# matrix = [
#     [1, 2],
#     [3, 4]
# ]
# total = 0
# for row in matrix:
#     for element in row:
#         total += element
# print("Sum =", total)


# # 14.
# matrix1 = [
#     [1, 2],
#     [3, 4]
# ]
# matrix2 = [
#     [5, 6],
#     [7, 8]
# ]
# result = [
#     [0, 0],
#     [0, 0]
# ]
# for i in range(2):
#     for j in range(2):
#         result[i][j] = matrix1[i][j] + matrix2[i][j]
# print("Addition of  matrix:")
# for row in result:
#     print(row)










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
    