# Student Performance Data Analysis

## Overview
A Python minor project analyzing a synthetic student dataset using Pandas, Matplotlib and Seaborn.

## Problem statement
Analyze academic performance, identify patterns, compare performance across cities, and examine relationships between study hours, attendance and marks.

## Objectives
- Load, inspect and clean CSV data.
- Filter, sort, group and aggregate student records.
- Calculate average marks and descriptive statistics.
- Generate all required Matplotlib and Seaborn charts.
- Identify the top five students, highest-performing city and students who may need support.
- Interpret correlation without claiming causation.

## Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, CSV and JupyterLab.

## Dataset
`dataset/student_performance.csv` contains 30 unique synthetic student records and the required eight attributes. The raw CSV intentionally contains missing values and one duplicate row to demonstrate preprocessing. These are sample records, not real student data.

## Installation
```bash
pip install -r requirements.txt
```

## Run in JupyterLab
Open `notebooks/student_performance_analysis.ipynb`, select a Python kernel and run all cells.

## Run as a script
From the project root:
```bash
python src/student_performance_analysis.py
```

All chart PNG files are saved in `visualizations/`. The report is in `reports/project_report.pdf`.

## Scope
This is a data-analysis and visualization project. Machine-learning model training, prediction and deployment are not required by the project brief.
