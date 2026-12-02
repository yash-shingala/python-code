# 1. First and Last Item
n = int(input())
numbers = list(map(int, input().split()))
print("First:", numbers[0])
print("Last:", numbers[-1])


# 2. Find an Item by Position
n = int(input())
colors = input().split()
position = int(input())
print(colors[position])

# 3. Access from the End
n = int(input())
foods = input().split()
print(foods[-2])


# 4. Update a List Item


n = int(input())
scores = list(map(int, input().split()))

position = int(input())
new_score = int(input())

scores[position] = new_score

print(scores)



# 5. Get the First Three Items


n = int(input())
numbers = list(map(int, input().split()))

print(numbers[:3])



# 6. Get Items from Middle to End


n = int(input())
letters = input().split()

print(letters[2:])



# 7. Pick Every Second Number


n = int(input())
numbers = list(map(int, input().split()))

print(numbers[::2])



# 8. Reverse a List with Slicing


n = int(input())
letters = input().split()

print(letters[::-1])



# 9. Add a New Item (append)


n = int(input())
numbers = list(map(int, input().split()))

new_number = int(input())

numbers.append(new_number)

print(numbers)



# 10. Add Several Items (extend)


n = int(input())
list1 = list(map(int, input().split()))

m = int(input())
list2 = list(map(int, input().split()))

list1.extend(list2)

print(list1)



# 11. Count a Value


n = int(input())
numbers = list(map(int, input().split()))

target = int(input())

print(numbers.count(target))



# 12. Sort Numbers


n = int(input())
numbers = list(map(int, input().split()))

numbers.sort()

print(numbers)



# 13. Read a Nested List


rows, columns = map(int, input().split())

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print(matrix[1][0])



# 14. Sum Each Matrix Row


rows, columns = map(int, input().split())

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(rows):
    total = 0

    for j in range(columns):
        total = total + matrix[i][j]

    print(total)



# 15. Add Two Matrices


rows, columns = map(int, input().split())

matrix1 = []
matrix2 = []

# Input first matrix
for i in range(rows):
    row = list(map(int, input().split()))
    matrix1.append(row)

# Input second matrix
for i in range(rows):
    row = list(map(int, input().split()))
    matrix2.append(row)

# Add both matrices
result = []

for i in range(rows):
    row = []

    for j in range(columns):
        value = matrix1[i][j] + matrix2[i][j]
        row.append(value)

    result.append(row)

# Print result matrix
for i in range(rows):
    for j in range(columns):
        print(result[i][j], end=" ")
    print()
