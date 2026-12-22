# Name: Daniya Yadav
# Roll Number: RU-25-10441

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Active"},
    {"ID": 2, "Name": "Ravi", "Branch": "ECE", "Score": 72, "Status": "Active"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 91, "Status": "Active"},
    {"ID": 4, "Name": "Kabir", "Branch": "ME", "Score": 64, "Status": "Active"},
    {"ID": 5, "Name": "Isha", "Branch": "ECE", "Score": 79, "Status": "Active"},
    {"ID": 6, "Name": "Arjun", "Branch": "CSE", "Score": 55, "Status": "Inactive"},
    {"ID": 7, "Name": "Maya", "Branch": "ME", "Score": 83, "Status": "Active"},
    {"ID": 8, "Name": "Dev", "Branch": "ECE", "Score": 95, "Status": "Active"},
    {"ID": 9, "Name": "Sara", "Branch": "CSE", "Score": 68, "Status": "Active"},
    {"ID": 10, "Name": "Om", "Branch": "ME", "Score": 74, "Status": "Active"}
]
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", newline="", encoding="utf-8") as file:
    loaded = list(csv.DictReader(file))
for row in loaded:
    row["ID"], row["Score"] = int(row["ID"]), int(row["Score"])

threshold = 70
cleaned = [row for row in loaded if row["Score"] >= threshold and row["Status"] == "Active"]
scores = [row["Score"] for row in loaded]
groups = defaultdict(list)
for row in loaded:
    groups[row["Branch"]].append(row["Score"])

summary = {
    "overall": {"mean": sum(scores) / len(scores), "min": min(scores), "max": max(scores), "count": len(scores)},
    "by_branch": {
        branch: {"mean": sum(values) / len(values), "min": min(values), "max": max(values), "count": len(values)}
        for branch, values in groups.items()
    },
    "threshold": threshold,
    "filtered_count": len(cleaned)
}
with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "records": cleaned}, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
    for r in cleaned
)
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student ETL Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #aaa;padding:9px;text-align:left}}th{{background:#203864;color:white}}
tr:nth-child(even){{background:#f2f5f9}}</style></head>
<body><h1>Student ETL Report</h1><p>Threshold: {threshold}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{html_rows}</table>
</body></html>"""
with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Summary:", json.dumps(summary, indent=2))
print(f"Exported {len(cleaned)} qualifying records to JSON, XML and HTML.")
