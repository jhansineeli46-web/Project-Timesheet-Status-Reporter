
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# Ensure reproducible dataset
random.seed(42)

# Project names
projects = {
    "Website Development": 200,
    "Mobile App Development": 250,
    "AI Chatbot": 180,
    "Data Analytics": 150,
    "Cloud Migration": 220,
    "E-Commerce Platform": 300,
    "CRM Integration": 160,
    "Cybersecurity": 190
}

# Sample task descriptions
tasks = [
    "Developed user interface components",
    "Fixed application bugs",
    "Completed backend API development",
    "Performed database optimization",
    "Conducted software testing",
    "Updated project documentation",
    "Attended project planning meeting",
    "Reviewed code and resolved issues",
    "Implemented new features",
    "Performed integration testing",
    "Worked on performance improvements",
    "Completed deployment activities",
    "Analyzed project requirements",
    "Updated application design",
    "Prepared weekly progress report"
]

# Masked employee IDs
employees = [f"EMP_{i:03d}" for i in range(1, 21)]

# Generate 240 records
records = []

start_date = datetime.today().date() - timedelta(days=6)

for i in range(240):

    project = random.choice(list(projects.keys()))

    employee = random.choice(employees)

    task = random.choice(tasks)

    date = start_date + timedelta(days=random.randint(0, 6))

    hours = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 11])

    # Include suspicious entries for testing
    if i % 35 == 0:
        hours = 14

    # Include a 24-hour entry for mandatory edge-case testing
    if i == 1:
        hours = 24

    budget_hours = projects[project]

    records.append({
        "entry_id": f"TS_{i + 1:04d}",
        "employee": employee,
        "project": project,
        "task": task,
        "date": date.strftime("%Y-%m-%d"),
        "hours": hours,
        "budget_hours": budget_hours
    })

# Convert records into DataFrame
df = pd.DataFrame(records)

# Create data folder if it does not exist
data_folder = Path(__file__).resolve().parent / "data"
data_folder.mkdir(parents=True, exist_ok=True)

# Save CSV file
file_path = data_folder / "timesheets.csv"

df.to_csv(file_path, index=False)

print("===================================")
print("TIMESHEET DATASET GENERATED SUCCESSFULLY")
print("===================================")
print(f"File location: {file_path}")
print(f"Total records: {len(df)}")
print(f"Total projects: {df['project'].nunique()}")
print(f"Total employees: {df['employee'].nunique()}")
print("Columns:", list(df.columns))
print("===================================")
