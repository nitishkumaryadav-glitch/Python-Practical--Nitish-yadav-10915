import csv
import json
import xml.etree.ElementTree as ET

# Create CSV file
students = [
    ["ID", "Name", "Category", "Price", "Status"],
    [1, "Amit", "A", 500, "Pass"],
    [2, "Rahul", "B", 600, "Pass"],
    [3, "Ravi", "A", 450, "Fail"],
    [4, "Neha", "B", 700, "Pass"],
    [5, "Pooja", "A", 550, "Pass"],
    [6, "Ankit", "C", 400, "Fail"],
    [7, "Riya", "B", 650, "Pass"],
    [8, "Sumit", "C", 300, "Pass"],
    [9, "Aman", "A", 800, "Pass"],
    [10, "Priya", "B", 750, "Pass"]
]

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(students)

# Read CSV
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

prices = [int(x["Price"]) for x in data]

print("Mean:", sum(prices)/len(prices))
print("Maximum:", max(prices))
print("Minimum:", min(prices))

# Filter records
filtered = [x for x in data if int(x["Price"]) >= 500]

# JSON file
with open("data.json", "w") as f:
    json.dump(filtered, f, indent=4)

# XML file
root = ET.Element("Students")

for item in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in item.items():
        ET.SubElement(student, key).text = value

ET.indent(root)
tree = ET.ElementTree(root)
tree.write("data.xml", encoding="utf-8", xml_declaration=True)

# HTML report
with open("report.html", "w") as f:
    f.write("<html><body><h2>Student Report</h2><table border='1'>")

    f.write("<tr><th>ID</th><th>Name</th><th>Price</th></tr>")

    for x in filtered:
        f.write(
            f"<tr><td>{x['ID']}</td>"
            f"<td>{x['Name']}</td>"
            f"<td>{x['Price']}</td></tr>"
        )

    f.write("</table></body></html>")

print("CSV, JSON, XML and HTML files created!")