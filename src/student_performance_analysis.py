from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
DATA_FILE = PROJECT / "dataset" / "student_performance.csv"
OUTPUT_DIR = PROJECT / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load and explore the CSV dataset
df = pd.read_csv(DATA_FILE)
print("FIRST FIVE RECORDS\\n", df.head())
print("\\nSHAPE:", df.shape)
print("\\nCOLUMNS:", list(df.columns))
print("\\nDATA TYPES\\n", df.dtypes)
print("\\nSTATISTICAL SUMMARY\\n", df.describe(include="all"))
print("\\nMISSING VALUES BEFORE CLEANING\\n", df.isnull().sum())
print("\\nDUPLICATES BEFORE CLEANING:", df.duplicated().sum())

# Clean missing values and duplicates
numeric_cols = ["Age", "Mathematics", "Science", "English", "Attendance", "Study Hours"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())
df["City"] = df["City"].fillna(df["City"].mode()[0])
df["Name"] = df["Name"].fillna("Unknown")
df = df.drop_duplicates().reset_index(drop=True)

# Calculate student averages and performance categories
subjects = ["Mathematics", "Science", "English"]
df["Average_Marks"] = df[subjects].mean(axis=1).round(2)
df["Performance_Category"] = pd.cut(df["Average_Marks"], [-1,59.99,74.99,89.99,100],
    labels=["Needs Improvement","Average","Good","Excellent"])
print("\\nCLEANED SHAPE:", df.shape)
print("\\nMISSING VALUES AFTER CLEANING\\n", df.isnull().sum())

# Filtering, sorting, grouping and aggregation
print("\\nATTENDANCE AT LEAST 85%\\n", df[df["Attendance"] >= 85][["Name","Attendance"]])
print("\\nSORTED STUDENTS\\n", df.sort_values("Average_Marks",ascending=False)[["Name","Average_Marks"]])
print("\\nCITY-WISE AGGREGATION\\n", df.groupby("City").agg(
    Student_Count=("Name","count"), Average_Marks=("Average_Marks","mean"),
    Average_Attendance=("Attendance","mean"), Average_Study_Hours=("Study Hours","mean")).round(2))
print("\\nSUBJECT AVERAGES\\n", df[subjects].mean().round(2))
print("\\nTOP FIVE STUDENTS\\n", df.nlargest(5,"Average_Marks")[["Name","City","Average_Marks"]])

# Mean, median, mode, range and standard deviation
for col in subjects + ["Attendance","Study Hours","Average_Marks"]:
    print(f"\\n{col}: mean={df[col].mean():.2f}, median={df[col].median():.2f}, "
          f"mode={df[col].mode().tolist()}, range={df[col].max()-df[col].min():.2f}, "
          f"standard deviation={df[col].std():.2f}")

# Matplotlib visualizations
plt.figure(figsize=(8,5)); df[subjects].mean().plot(kind="bar",title="Average Marks by Subject")
plt.ylabel("Average Marks"); plt.xlabel("Subject"); plt.ylim(0,100); plt.tight_layout()
plt.savefig(OUTPUT_DIR/"bar_chart.png",dpi=150); plt.show(); plt.close()

plt.figure(figsize=(9,5)); plt.plot(df["Name"],df["Average_Marks"],marker="o")
plt.title("Student Academic Performance"); plt.xlabel("Student"); plt.ylabel("Average Marks")
plt.xticks(rotation=75); plt.tight_layout(); plt.savefig(OUTPUT_DIR/"line_chart.png",dpi=150); plt.show(); plt.close()

plt.figure(figsize=(7,7)); df["Performance_Category"].value_counts().plot(kind="pie",autopct="%1.1f%%")
plt.title("Distribution of Performance Categories"); plt.ylabel(""); plt.tight_layout()
plt.savefig(OUTPUT_DIR/"pie_chart.png",dpi=150); plt.show(); plt.close()

for bins in [5,10,15]:
    plt.figure(figsize=(8,5)); plt.hist(df["Average_Marks"],bins=bins,edgecolor="black")
    plt.title(f"Distribution of Average Marks ({bins} bins)"); plt.xlabel("Average Marks")
    plt.ylabel("Number of Students"); plt.tight_layout()
    plt.savefig(OUTPUT_DIR/f"histogram_{bins}_bins.png",dpi=150); plt.show(); plt.close()

# Seaborn visualizations
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8,5)); sns.scatterplot(data=df,x="Study Hours",y="Average_Marks",hue="City",s=90)
plt.title("Study Hours vs Academic Performance"); plt.tight_layout()
plt.savefig(OUTPUT_DIR/"scatter_plot.png",dpi=150); plt.show(); plt.close()

plt.figure(figsize=(8,5)); sns.boxplot(data=df[subjects]); plt.title("Distribution of Marks by Subject")
plt.ylabel("Marks"); plt.tight_layout(); plt.savefig(OUTPUT_DIR/"box_plot.png",dpi=150); plt.show(); plt.close()

plt.figure(figsize=(8,5)); sns.countplot(data=df,x="City",hue="City",legend=False)
plt.title("Number of Students by City"); plt.xlabel("City"); plt.ylabel("Student Count")
plt.tight_layout(); plt.savefig(OUTPUT_DIR/"count_plot.png",dpi=150); plt.show(); plt.close()

plt.figure(figsize=(8,6)); sns.heatmap(df[numeric_cols+["Average_Marks"]].corr(),annot=True,cmap="coolwarm",fmt=".2f",vmin=-1,vmax=1)
plt.title("Correlation Heatmap"); plt.tight_layout()
plt.savefig(OUTPUT_DIR/"correlation_heatmap.png",dpi=150); plt.show(); plt.close()

# Correlation and academic support findings
print("\\nCORRELATION MATRIX\\n",df[["Study Hours","Attendance","Average_Marks"]].corr().round(3))
print("\\nSTUDENTS BELOW 70 AVERAGE (review for support)\\n",
      df[df["Average_Marks"]<70][["Name","City","Average_Marks","Attendance","Study Hours"]])
print("\\nHIGHEST-PERFORMING CITY:",df.groupby("City")["Average_Marks"].mean().idxmax())
print("Charts saved to:",OUTPUT_DIR)
