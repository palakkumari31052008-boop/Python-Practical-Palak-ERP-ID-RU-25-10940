# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

# Create a sample CSV file with 10 records.
sample_records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"],
    [2, "Diya", "AIML", 92, "Pass"],
    [3, "Rohan", "CSE", 67, "Pass"],
    [4, "Meera", "ECE", 74, "Pass"],
    [5, "Kabir", "AIML", 55, "Pass"],
    [6, "Anaya", "ECE", 39, "Fail"],
    [7, "Ishaan", "CSE", 81, "Pass"],
    [8, "Sara", "AIML", 96, "Pass"],
    [9, "Vihaan", "ECE", 61, "Pass"],
    [10, "Tara", "CSE", 45, "Pass"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(sample_records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)

for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = float(record["Score"])

scores = [record["Score"] for record in records]
groups = defaultdict(list)
for record in records:
    groups[record["Branch"]].append(record["Score"])

summary = {
    "total_records": len(records),
    "overall_mean": round(sum(scores) / len(scores), 2),
    "minimum_score": min(scores),
    "maximum_score": max(scores),
    "branch_summary": {}
}

for branch, values in groups.items():
    summary["branch_summary"][branch] = {
        "count": len(values),
        "mean": round(sum(values) / len(values), 2),
        "min": min(values),
        "max": max(values)
    }

threshold = 60
cleaned = [record for record in records if record["Score"] >= threshold]

with open("students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "qualified_records": cleaned}, file, indent=4)

root = ET.Element("Students")
for record in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in record.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="    ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

rows = ""
for record in cleaned:
    rows += "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in record.values()) + "</tr>\n"

html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Student ETL Report</title>
<style>
body {{ font-family: Arial; margin: 30px; background: #f4f7fb; }}
h1 {{ color: #234; }}
table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #bbb; padding: 10px; text-align: left; }}
th {{ background: #234; color: white; }}
tr:nth-child(even) {{ background: #eef2f7; }}
</style>
</head>
<body>
<h1>Qualified Student Report (Score >= {threshold})</h1>
<p>Total records: {len(records)} | Qualified records: {len(cleaned)}</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}
</table>
</body>
</html>"""

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("CSV file created: students.csv")
print("Summary:", json.dumps(summary, indent=2))
print("Qualified students:", len(cleaned))
print("Exported files: students.json, students.xml, students.html")
