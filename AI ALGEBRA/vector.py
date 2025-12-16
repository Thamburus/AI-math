import csv

data = []

with open("/home/thamburus/Desktop/study-coding/AI/AI MATH/AI ALGEBRA/generated_values.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        data.append(row)

print(data)
