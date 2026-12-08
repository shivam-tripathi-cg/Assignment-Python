#q1
d1 = {"name": "Asha", "age": 19}
print(d1)

#q2
d2 = {"name": "Ravi", "city": "Pune"}
key2 = "city"
print(d2[key2])

#q3
d3 = {"item": "pen", "price": 10}
d3["price"] = 15
print(d3)

#q4
d4 = {"name": "Mina"}
d4["course"] = "Python"
print(d4)

#q5
d5 = {"red": "#f00", "green": "#0f0", "blue": "#00f"}
key5 = "green"
del d5[key5]
print(d5)

#q6
d6 = {"Math": 90, "Science": 85, "English": 88}
for subject, mark in d6.items():
    print(subject, mark)

#q7
d7 = {"name": "Arun", "age": 20}
key7 = "city"
print(d7.get(key7, "Unknown"))

#q8
d8 = {"book": 120, "pen": 15, "bag": 500}
print(sum(d8.values()))

#q9
d9_a = {"a": 1, "b": 2}
d9_b = {"b": 5, "c": 3}
print(d9_a | d9_b)

#q10
words10 = "apple pear apple mango pear apple".split()
counts10 = {}
for w in words10:
    counts10[w] = counts10.get(w, 0) + 1
print(counts10)

#q11
d11 = {"Asha": 82, "Ravi": 95, "Mina": 88}
top_student = max(d11, key=d11.get)
print(top_student, d11[top_student])

#q12
d12 = {"Asha": {"Math": 90, "Science": 85}, "Ravi": {"Math": 78, "Science": 92}}
student12 = "Ravi"
subject12 = "Science"
print(d12[student12][subject12])

#q13
d13 = {"Asha": 101, "Ravi": 102, "Mina": 103}
inv13 = {v: k for k, v in d13.items()}
print(inv13)

#q14
d14 = {"tea": 40, "coffee": 80, "juice": 60, "water": 20}
min_price14 = 60
for item in sorted(d14):
    if d14[item] >= min_price14:
        print(item)

#q15
d15 = {"Sales": ["Asha", "Ravi"], "Tech": ["Mina", "Ravi"]}
emp_depts = {}
for dept, emps in d15.items():
    for emp in emps:
        emp_depts.setdefault(emp, []).append(dept)
for emp in sorted(emp_depts):
    print(f"{emp}: {', '.join(emp_depts[emp])}")