# Grade Generator – GPA Calculator

## Overview
The **Grade Generator** is a Python based application that lets students calculate their GPA before official transcripts are released. It allows users to enter:

- Formative Assignments (FA)
- Summative Assignments (SA)

The program validates user input, applies weight-based grade calculations, and generates:

- Total Formative Score  
- Total Summative Score  
- Overall Grade  
- GPA (out of 5.0)  
- Pass/Fail Status  
- Required Resubmissions (if any)

Assignment data is saved automatically in a CSV file named `grades.csv`.

---

## Features

- Validates input for:
  - Assignment category (FA/SA)
  - Assignment name (letters and hyphens only)
  - Grade (0–100)
  - Weight (numeric)
- Ensures cumulative weight limits:
  - Formative total = 60%
  - Summative total = 40%
- Calculates:
  - Weighted score per assignment
  - Total FA and SA scores
  - Final cumulative grade
  - GPA on a 5.0 scale
- Determines pass/fail status based on:
  - Minimum 50% of each category’s total weight
- Stores all assignments in a CSV file
- Allows multiple entries in one session

---

## ⚙️ How It Works

### Step 1 – User Inputs
For each assignment, the program collects:

- Category (`FA` or `SA`)
- Assignment name
- Assignment grade (0–100)
- Weight (numeric)

### Step 2 – Weighted Calculation

Weighted Score = (grade / 100) × weight

shell

### Step 3 – GPA Calculation

GPA = ((Total FA + Total SA) / 100) × 5.0

bash

### Step 4 – Result Output
The program displays:

- Total Formative Score (out of 60)
- Total Summative Score (out of 40)
- Final Total Grade
- GPA (4 decimal places)
- Status (Pass/Fail)
- Required resubmissions (if applicable)

---

## CSV Output

All entries are appended to:

grades.csv

Format:

AssignmentName, Category, Grade, Weight


---

## Code Structure

### Main Components

- `Assignment` Class
  - Stores assignment data
  - Computes weighted grades
  - Returns total category and overall scores
  - Calculates GPA

- Main Program Loop
  - Prompts user for data
  - Validates inputs
  - Writes to CSV
  - Shows computed progress

---

## Running the Program

### Requirements
- Python 3.x installed

### Steps

1. Download or clone the project
2. Ensure `grades.csv` exists (it is created automatically on first run)
3. Run the program in terminal:

```bash
python grade_generator.py
Follow the on-screen instructions

Example of the final output
bash

---RESULTS---
Total Formative: 48.2 / 60
Total Summative: 30.0 / 40
Total Grade: 78.2 / 100
GPA: 3.91
Status: Pass
Resubmission: None

