# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 91, "Pass"],
    [3, "Karan", "CSE", 67, "Pass"],
    [4, "Neha", "ECE", 42, "Pass"],
    [5, "Rahul", "IT", 29, "Fail"],
    [6, "Priya", "CSE", 78, "Pass"],
    [7, "Arjun", "ECE", 88, "Pass"],
    [8, "Meena", "IT", 73, "Pass"],
    [9, "Dev", "CSE", 55, "Pass"],
    [10, "Tina", "ECE", 95, "Pass"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

with open("students.csv", newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = float(record["Score"])

cleaned = [r for r in records if r["Score"] >= 50]
scores = [r["Score"] for r in records]
groups = defaultdict(list)
for record in records:
    groups[record["Branch"]].append(record["Score"])

summary = {
    "count": len(records),
    "mean": round(sum(scores) / len(scores), 2),
    "min": min(scores),
    "max": max(scores),
    "count_per_branch": {branch: len(values) for branch, values in groups.items()}
}
with open("students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "qualified_records": cleaned}, file, indent=4)

root = ET.Element("Students")
for record in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in record.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html = """<!DOCTYPE html><html><head><title>Student Report</title>
<style>body{font-family:Arial}table{border-collapse:collapse}
th,td{border:1px solid #777;padding:8px}th{background:#ddd}</style>
</head><body><h2>Qualified Student Report</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"""
for r in cleaned:
    html += "<tr>" + "".join(f"<td>{escape(str(r[k]))}</td>"
                             for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>"
html += "</table></body></html>"
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Summary:", summary)
print("Qualified records:", len(cleaned))
print("Created students.csv, students.json, students.xml and students.html")
