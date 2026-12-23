import csv
from Data.VNresponses import data

# Create a set of Kurisu lines without duplicates
kurisu_lines = set()
with open("Data/VNKurisuDialogues.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if len(row) < 2:
            continue
        name, response = row[0], row[1]
        if name.strip() == "Kurisu":
            kurisu_lines.add(response.strip())

# Writes matched questions and responses to a new text file
with open("Data/training_data.txt", "w", encoding="utf-8") as out:
    for question, responses in data.items():
        for response in responses:
            response = response.strip()
            if response in kurisu_lines:
                out.write(f"<me> {question}\n<Kurisu> {response}\n")

print("Training data written to training_data.txt")