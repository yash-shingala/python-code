n = 4

matrix = [[0 for j in range(n)] for i in range(n)]
top = 0
bottom = n - 1
left = 0
right = n - 1

num = 1

while top <= bottom and left <= right:

    # 1. Left to Right
    for i in range(left, right + 1):
        matrix[top][i] = num
        num = num + 1

    top = top + 1

    # 2. Top to Bottom
    for i in range(top, bottom + 1):
        matrix[i][right] = num
        num = num + 1

    right = right - 1

    # 3. Right to Left
    if top <= bottom:
        for i in range(right, left - 1, -1):
            matrix[bottom][i] = num
            num = num + 1

        bottom = bottom - 1

    # 4. Bottom to Top
    if left <= right:
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = num
            num = num + 1

        left = left + 1

# Print matrix
for i in range(n):
    for j in range(n):
        print(matrix[i][j], end="\t")
    print()