#  Module Questions--

# q1
nums = (10, 20, 30, 40, 50)
print(nums)

# q2
person = ("Aarav", 20, "Ahmedabad")
print(person[0])
print(person[1])
print(person[2])

# q3
fruits = ("apple", "banana", "mango", "orange", "grapes", "kiwi")
print(fruits[0])
print(fruits[2])
print(fruits[-1])

# q4
nums = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(nums[2:7])

# q5
nums = (1, 2, 3, 4, 5)
print(nums[::-1])

# q6
t1 = (1, 2, 3)
t2 = (4, 5, 6)
joined = t1 + t2
print(joined)

# q7
t = ("hi", "bye")
print(t * 3)

# q8
nums = (10, 25, 50, 75, 100)
print(50 in nums)

# q9
nums = (10, 20, 10, 30, 10, 40)
print(nums.count(10))

# q10
nums = (15, 4, 28, 9, 12)
print("Smallest:", min(nums))
print("Largest:", max(nums))
print("Total:", sum(nums))

# q11
items = ("pen", "book", "eraser", "scale")
for item in items:
    print(item)

# q12
single = (42,)
print(single)
print(type(single))

# q13
t = (1, 2, 3)
# t[0] = 10  # TypeError: 'tuple' object does not support item assignment
# Tuples are immutable in Python, so once created, their elements cannot be modified in place.

# q14
student = ("Riya", 19, 92)
name, age, marks = student
print(name)
print(age)
print(marks)

# q15
a = 5
b = 10
a, b = b, a
print("a:", a)
print("b:", b)

# Assignment--

# q1
t = (4, 7, 9)
print(t)

# q2
colors = ("red", "blue", "green", "yellow")
print(colors[0])
print(colors[-1])

# q3
nums = (12, 5, 8, 20, 3)
print(len(nums))

# q4
fruits = ("apple", "mango", "pear")
fruit = "mango"
print(fruit in fruits)

# q5
nums = (2, 4, 6, 8, 10, 12)
print(nums[1:4])

# q6
t1 = (1, 3, 5)
t2 = (2, 4)
print(t1 + t2)

# q7
t = ("ha", "ho")
times = 3
print(t * times)

# q8
nums = (5, 2, 5, 7, 5, 9)
target = 5
print(nums.count(target))

# q9
nums = (14, 3, 9, 6)
print(min(nums))
print(max(nums))
print(sum(nums))

# q10
person = ("Mina", 21, "Pune")
name, age, city = person
print(name)
print(age)
print(city)

# q11
nums = (3, 6, 9, 12, 15)
print(nums[::-1])

# q12
nums = (10, 20, 30, 40, 50)
first, *middle, last = nums
print(first)
print(middle)
print(last)

# q13
nums = (8, 4, 6, 4, 2)
val = 4
print(nums.index(val))

# q14
nums = (5, 10, 15, 20)
new_nums = nums + (25,)
print(new_nums)

# q15
a = 7
b = 12
a, b = b, a
print(a)
print(b)

#  Assignment Questions

#q1
t1 = (4, 7, 9)
print(t1)

#q2
colors = ("red", "blue", "green", "yellow")
print(colors[0])
print(colors[-1])

#q3
nums3 = (12, 5, 8, 20, 3)
print(len(nums3))

#q4
fruits = ("apple", "mango", "pear")
fruit_to_check = "mango"
print(fruit_to_check in fruits)

#q5
nums5 = (2, 4, 6, 8, 10, 12)
print(nums5[1:4])

#q6
t6_a = (1, 3, 5)
t6_b = (2, 4)
print(t6_a + t6_b)

#q7
t7 = ("ha", "ho")
repeat_count = 3
print(t7 * repeat_count)

#q8
nums8 = (5, 2, 5, 7, 5, 9)
target = 5
print(nums8.count(target))

#q9
nums9 = (14, 3, 9, 6)
print(min(nums9))
print(max(nums9))
print(sum(nums9))

#q10
person = ("Mina", 21, "Pune")
name, age, city = person
print(name)
print(age)
print(city)

#q11
nums11 = (3, 6, 9, 12, 15)
print(nums11[::-1])

#q12
nums12 = (10, 20, 30, 40, 50)
first, *middle, last = nums12
print(first)
print(middle)
print(last)

#q13
nums13 = (8, 4, 6, 4, 2)
val_to_find = 4
print(nums13.index(val_to_find))

#q14
nums14 = (5, 10, 15, 20)
new_nums14 = nums14 + (25,)
print(new_nums14)

#q15
a = 7
b = 12
a, b = b, a
print(a)
print(b)