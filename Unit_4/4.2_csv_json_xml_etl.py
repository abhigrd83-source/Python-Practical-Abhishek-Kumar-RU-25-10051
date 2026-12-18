# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV to JSON & XML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "AIML", 91, "Pass"],
    [3, "Karan", "CSE", 67, "Pass"],
    [4, "Neha", "ECE", 45, "Fail"],
    [5, "Rohit", "AIML", 78, "Pass"],
    [6, "Sara", "ECE", 88, "Pass"],
    [7, "Dev", "CSE", 73, "Pass"],
    [8, "Isha", "AIML", 59, "Fail"],
    [9, "Mohan", "ECE", 62, "Pass"],
    [10, "Tina", "CSE", 95, "Pass"]
]

# Create CSV input file.
with open("students.csv", "w", newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(records)

# Read CSV input file.
with open("students.csv", "r") as csv_file:
    students = list(csv.DictReader(csv_file))

for student in students:
    student["ID"] = int(student["ID"])
    student["Score"] = int(student["Score"])

# Calculate mean, minimum, maximum and count for each branch.
branch_scores = defaultdict(list)
for student in students:
    branch_scores[student["Branch"]].append(student["Score"])

summary = {}
for branch, scores in branch_scores.items():
    summary[branch] = {
        "mean": round(statistics.mean(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores)
    }

# Keep records meeting the threshold.
threshold = 60
filtered_students = [student for student in students if student["Score"] >= threshold]

# Export cleaned data to JSON.
with open("students.json", "w") as json_file:
    json.dump({"summary": summary, "students": filtered_students}, json_file, indent=4)

# Export cleaned data to XML.
root = ET.Element("Students")
for student_data in filtered_students:
    student_element = ET.SubElement(root, "Student")
    for key, value in student_data.items():
        ET.SubElement(student_element, key).text = str(value)

ET.indent(root, space="    ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# Export a styled HTML table report.
html_content = """<!DOCTYPE html>
<html>
<head>
<title>Student Report</title>
<style>
body { font-family: Arial; margin: 25px; }
h2 { color: #234; }
table { border-collapse: collapse; width: 80%; }
th, td { border: 1px solid #777; padding: 8px; text-align: left; }
th { background-color: #dce8f2; }
tr:nth-child(even) { background-color: #f2f2f2; }
</style>
</head>
<body>
<h2>Student Score Report</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
"""
for student in filtered_students:
    html_content += "<tr>"
    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html_content += "<td>" + str(student[key]) + "</td>"
    html_content += "</tr>"

html_content += "</table></body></html>"

with open("students.html", "w") as html_file:
    html_file.write(html_content)

print("Branch summary:", summary)
print("Threshold:", threshold)
print("Records after filtering:", len(filtered_students))
print("Created students.csv, students.json, students.xml and students.html.")
