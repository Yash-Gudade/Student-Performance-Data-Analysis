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

## Summary of Analysis

The project analyzes 30 unique student records after data cleaning. It calculates average marks, descriptive statistics, attendance patterns, study hours and city-wise performance.

The analysis includes:
- Data cleaning and removal of duplicate records.
- Handling missing values.
- Filtering, sorting and grouping student records.
- Calculating mean, median and standard deviation.
- Identifying the top five students.
- Comparing academic performance across cities.
- Identifying students who may need academic support.
- Correlation analysis between study hours, attendance and marks.

## Sample Visualizations

The project generates the following visualizations using Matplotlib and Seaborn:

### Average Marks by Subject
![Average Marks](visualizations/bar_chart.png)

### Student Performance
![Student Performance](visualizations/line_chart.png)

### Study Hours vs Academic Performance
![Study Hours](visualizations/scatter_plot.png)

### Correlation Heatmap
![Correlation Heatmap](visualizations/correlation_heatmap.png)

More charts are available in the `visualizations` folder.

## Key Findings

- Pune has the highest average performance among the cities, with 89.57 marks.
- Science has the highest subject average, with 81.20 marks.
- Study hours and average marks have a positive correlation of 0.97.
- Attendance and average marks have a positive correlation of 0.99.
- Six students have an average below the project's 70-mark support threshold.
