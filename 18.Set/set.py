#q1
s1 = {4, 2, 4, 7}
print(s1)

#q2
s2 = {1, 3, 5, 7}
val2 = 5
print(val2 in s2)

#q3
s3 = {2, 4, 6}
s3.add(8)
print(s3)

#q4
s4 = {10, 20, 30, 40}
s4.remove(20)
print(s4)

#q5
s5 = {"red", "blue", "red", "green", "blue"}
print(len(s5))

#q6
a6 = {1, 2, 3}
b6 = {3, 4, 5}
print(a6 | b6)

#q7
a7 = {2, 4, 6, 8}
b7 = {1, 2, 3, 4}
print(a7 & b7)

#q8
a8 = {1, 2, 3, 4}
b8 = {3, 4, 5}
print(a8 - b8)

#q9
a9 = {1, 2, 3, 4}
b9 = {3, 4, 5, 6}
print(a9 ^ b9)

#q10
s10 = {5, 10, 15, 20}
to_remove10 = [10, 25]
for item in to_remove10:
    s10.discard(item)
print(s10)

#q11
a11 = {101, 102, 103, 104, 105}
b11 = {103, 104, 105, 106}
print(len(a11 & b11))

#q12
a12 = {1, 2, 3, 4}
b12 = {3, 4, 5, 6}
print(a12 - b12)
print(b12 - a12)

#q13
a13 = {"Asha", "Ben", "Dev"}
b13 = {"Ben", "Cara", "Dev", "Eli"}
print(len(a13 | b13))

#q14
req14 = {"Python", "SQL", "Git"}
cand14 = {"Python", "Git", "HTML"}
print(req14 - cand14)

#q15
a15 = {1, 2, 3, 4}
b15 = {2, 3, 5}
c15 = {3, 4, 6}
res15 = ((a15 & b15) | (b15 & c15) | (a15 & c15)) - (a15 & b15 & c15)
print(res15)