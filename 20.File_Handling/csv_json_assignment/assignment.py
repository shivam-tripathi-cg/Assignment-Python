import csv
import json

#q1
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        print(f"{row[0]}: {row[1]}")

#q2
products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
with open("products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "price"])
    writer.writerows(products)

#q3
new_record = [103, "Amit"]
with open("employees.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(new_record)

#q4
with open("student.json", "r") as f:
    data = json.load(f)
print("Name:", data["name"])
print("Age:", data["age"])
print("Course:", data["course"])

#q5
profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open("profile.json", "w") as f:
    json.dump(profile, f, indent=4)

#q6
marks = []
with open("marks.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        marks.append(int(row["marks"]))
if len(marks) == 0:
    print("No records found")
else:
    total = sum(marks)
    avg = total / len(marks)
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")

#q7
with open("students.csv", "r") as fin, open("passed.csv", "w", newline="") as fout:
    reader = csv.DictReader(fin)
    writer = csv.DictWriter(fout, fieldnames=["name", "marks"])
    writer.writeheader()
    for row in reader:
        if int(row["marks"]) >= 40:
            writer.writerow(row)

#q8
search = input("Enter product name: ").lower()
found = False
with open("products.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["name"].lower() == search:
            print(f"{row['name']}: {row['price']}")
            found = True
            break
if not found:
    print("Product not found")

#q9
with open("students.json", "r") as f:
    students = json.load(f)
if len(students) == 0:
    print("No students found")
else:
    max_marks = max(s["marks"] for s in students)
    for s in students:
        if s["marks"] == max_marks:
            print(f"{s['name']}: {s['marks']}")

#q10
pid = int(input("Enter product ID: "))
new_qty = int(input("Enter new quantity: "))
with open("inventory.json", "r") as f:
    inventory = json.load(f)
found = False
for item in inventory:
    if item["id"] == pid:
        item["quantity"] = new_qty
        found = True
        break
if found:
    with open("inventory.json", "w") as f:
        json.dump(inventory, f, indent=4)
else:
    print("Product not found")

#q11
students_list = []
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        students_list.append({"name": row["name"], "marks": int(row["marks"])})
with open("students.json", "w") as f:
    json.dump(students_list, f, indent=4)

#q12
with open("employees.json", "r") as f:
    employees = json.load(f)
with open("employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department"])
    writer.writeheader()
    for emp in employees:
        writer.writerow(emp)

#q13
summary = {}
with open("employees.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        if dept not in summary:
            summary[dept] = {"count": 0, "total_salary": 0}
        summary[dept]["count"] += 1
        summary[dept]["total_salary"] += salary
with open("summary.json", "w") as f:
    json.dump(summary, f, indent=4)

#q14
with open("results.json", "r") as f:
    results = json.load(f)
with open("report.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "total", "average", "result"])
    for s in results:
        marks_vals = list(s["marks"].values())
        total = sum(marks_vals)
        avg = total / len(marks_vals)
        status = "Pass" if all(m >= 40 for m in marks_vals) else "Fail"
        writer.writerow([s["name"], total, f"{avg:.2f}", status])

#q15
with open("products.json", "r") as f:
    products_data = json.load(f)
sales_summary = {}
total_revenue = 0
with open("sales.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid = row["product_id"]
        qty = int(row["quantity"])
        name = products_data[pid]["name"]
        rev = products_data[pid]["price"] * qty
        total_revenue += rev
        if pid not in sales_summary:
            sales_summary[pid] = {"name": name, "quantity_sold": 0, "revenue": 0}
        sales_summary[pid]["quantity_sold"] += qty
        sales_summary[pid]["revenue"] += rev
report = {"products": sales_summary, "total_revenue": total_revenue}
with open("sales_report.json", "w") as f:
    json.dump(report, f, indent=4)