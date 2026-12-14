#q1
name = input("Enter student name: ")
f = open("students.txt", "w")
f.write(name)
f.close()

#q2
f = open("message.txt", "r")
print(f.read())
f.close()

#q3
f = open("subjects.txt", "r")
print(f.readline(), end="")
print(f.readline(), end="")
f.close()

#q4
f = open("colors.txt", "r")
print(f.readlines())
f.close()

#q5
new_name = input("Enter new student name: ")
f = open("students.txt", "a")
f.write(new_name + "\n")
f.close()

#q6
with open("notes.txt", "r") as f:
    print("Total lines:", len(f.readlines()))

#q7
with open("story.txt", "r") as f:
    words = f.read().split()
    print("Total words:", len(words))

#q8
with open("marks.txt", "r") as f:
    marks = [int(line.strip()) for line in f if line.strip()]
    if marks:
        total = sum(marks)
        print("Total:", total)
        print("Average:", total / len(marks))
    else:
        print("No marks available")

#q9
with open("source.txt", "r") as src, open("destination.txt", "w") as dest:
    dest.write(src.read())

#q10
with open("../data/marks.txt", "r") as f:
    print(f.read(), end="")

#q11
with open("numbers.txt", "r") as f, open("even.txt", "w") as even_f, open("odd.txt", "w") as odd_f:
    for line in f:
        if line.strip():
            num = int(line.strip())
            if num % 2 == 0:
                even_f.write(f"{num}\n")
            else:
                odd_f.write(f"{num}\n")

#q12
with open("raw.txt", "r") as raw_f, open("clean.txt", "w") as clean_f:
    for line in raw_f:
        if line.strip():
            clean_f.write(line)

#q13
search_word = input("Enter search word: ").lower()
with open("message.txt", "r") as f:
    words = f.read().lower().split()
    print("Occurrences:", words.count(search_word))

#q14
with open("marks.txt", "r") as marks_f, open("result.txt", "w") as res_f:
    for line in marks_f:
        if line.strip():
            name, mark = line.strip().split()
            status = "Pass" if int(mark) >= 40 else "Fail"
            res_f.write(f"{name} {status}\n")

#q15
new_message = input("Enter new message: ")
f = open("diary.txt", "a")
f.close()

with open("diary.txt", "r") as f:
    content = f.read()

with open("diary.txt", "a") as f:
    if content and not content.endswith("\n"):
        f.write("\n" + new_message)
    else:
        f.write(new_message)