
import sqlite3
import csv
import os

# Get project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# File paths
csv_path = os.path.join(
    BASE_DIR,
    "data",
    "career_path_in_all_field.csv"
)

db_path = os.path.join(
    BASE_DIR,
    "database",
    "skill2career.db"
)

# Check CSV file
if not os.path.exists(csv_path):
    print("ERROR: CSV file not found!")
    print("Please check your data folder.")
    exit()

# Connect to SQLite
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Read CSV file
with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)
    columns = reader.fieldnames

    # Create dataset table
    column_definitions = []

    for column in columns:
        if column == "GPA":
            column_definitions.append(f'"{column}" REAL')
        elif column in ("Field", "Career"):
            column_definitions.append(f'"{column}" TEXT')
        else:
            column_definitions.append(f'"{column}" INTEGER')

    cursor.execute("DROP TABLE IF EXISTS career_dataset")

    cursor.execute(
        "CREATE TABLE career_dataset ("
        "career_id INTEGER PRIMARY KEY AUTOINCREMENT, "
        + ", ".join(column_definitions)
        + ")"
    )

    # Insert records
    placeholders = ", ".join(["?"] * len(columns))

    query = (
        "INSERT INTO career_dataset ("
        + ", ".join(f'"{col}"' for col in columns)
        + ") VALUES (" + placeholders + ")"
    )

    count = 0

    for row in reader:
        values = []

        for column in columns:
            value = row[column]

            if value == "":
                values.append(None)
            elif column == "GPA":
                values.append(float(value))
            elif column in ("Field", "Career"):
                values.append(value)
            else:
                values.append(int(value))

        cursor.execute(query, values)
        count += 1

connection.commit()

print("Dataset imported successfully!")
print("Total records:", count)

connection.close()
