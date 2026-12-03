# q1
nums = [12, 7, 19, 4, 25]
print("First:", nums[0])
print("Last:", nums[-1])

# q2
colors = ["red", "blue", "green", "yellow"]
pos = 2
print(colors[pos])

# q3
foods = ["bread", "rice", "pasta", "soup", "salad"]
print(foods[-2])

# q4
scores = [60, 75, 80, 90]
pos = 1
new_score = 85
scores[pos] = new_score
print(scores)

# q5
nums = [3, 6, 9, 12, 15, 18]
print(nums[:3])

# q6
letters = ["a", "b", "c", "d", "e"]
print(letters[2:])

# q7
nums = [2, 4, 6, 8, 10, 12, 14]
print(nums[::2])

# q8
letters = ["p", "y", "t", "h", "o"]
print(letters[::-1])

# q9
nums = [5, 10, 15]
nums.append(20)
print(nums)

# q10
list1 = [1, 2, 3]
list2 = [4, 5]
list1.extend(list2)
print(list1)

# q11
nums = [4, 2, 4, 7, 4, 9]
target = 4
print(nums.count(target))

# q12
nums = [8, 3, 10, 1, 6]
nums.sort()
print(nums)

# q13
matrix = [
    [11, 12, 13],
    [21, 22, 23]
]
print(matrix[1][0])

# q14
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
for row in matrix:
    print(sum(row))

# q15
mat1 = [
    [1, 2],
    [3, 4]
]
mat2 = [
    [5, 6],
    [7, 8]
]

for i in range(len(mat1)):
    result_row = []
    for j in range(len(mat1[0])):
        result_row.append(mat1[i][j] + mat2[i][j])
    print(*result_row)



# Module Questions--

# q1
nums = [10, 20, 30, 40, 50]
print(nums[0])
print(nums[-1])

# q2
students = ["Aarav", "Diya", "Kabir", "Rohan", "Meera"]
students[1] = "Ananya"
print(students)

# q3
numbers = [2, 4, 6, 8, 10]
for n in numbers:
    print(n)

# q4
arr = [1, 2, 3]
arr.append(4)
print("append:", arr)

arr.insert(1, 99)
print("insert:", arr)

arr.extend([5, 6])
print("extend:", arr)

# q5
colors = ["red", "blue", "green", "yellow"]
colors.remove("blue")
print("after remove:", colors)

removed_item = colors.pop()
print("popped:", removed_item)
print("after pop:", colors)

# q6
fruits = ["apple", "banana", "mango"]
print("mango" in fruits)
print("grapes" in fruits)

# q7
items = [11, 22, 33, 44, 55, 66]
print(len(items))

# q8
ten_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(ten_list[:5])

# q9
letters = ["a", "b", "c", "d", "e", "f"]
print(letters[::2])

# q10
original = [10, 20, 30, 40, 50]
reversed_copy = original[::-1]
print("reversed:", reversed_copy)
print("original:", original)

# q11
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(grid[1][1])

# q12
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()

# q13
m = [
    [5, 10],
    [15, 20]
]
total = 0
for row in m:
    for val in row:
        total += val
print(total)

# q14
a = [
    [1, 2],
    [3, 4]
]
b = [
    [5, 6],
    [7, 8]
]
res = [
    [0, 0],
    [0, 0]
]

for i in range(2):
    for j in range(2):
        res[i][j] = a[i][j] + b[i][j]

print(res)