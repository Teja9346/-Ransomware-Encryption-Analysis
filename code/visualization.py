import matplotlib.pyplot as plt
import seaborn as sns
import json
import pandas as pd

# Step 1: Load the JSON data
try:
    with open('file_analysis_report.json') as f:
        data = json.load(f)
except FileNotFoundError:
    print("Error: The file 'file_analysis_report.json' was not found.")
    exit()

# Step 2: Inspect the first few entries in the data
if not data:
    print("Warning: The data is empty!")
else:
    print("First 5 entries in the data:", data[:5])

# Step 3: Extract 'Entropy' and 'Detected Type' safely, handle missing or invalid data
entropy_values = [file.get('Entropy') for file in data if file.get('Entropy') is not None]
file_types = [file.get('Detected Type', 'Unknown') for file in data if file.get('Detected Type') is not None]

# Step 4: Check if the lists are populated
if not entropy_values or not file_types:
    print("Warning: The 'Entropy' or 'Detected Type' data is missing or empty. Check your data.")
else:
    print("First 5 entropy values:", entropy_values[:5])
    print("First 5 file types:", file_types[:5])

# Step 5: Plotting - Entropy Distribution (Histogram)
if entropy_values:  # Only plot if we have data
    plt.figure(figsize=(10, 6))
    sns.histplot(entropy_values, bins=30, kde=True)
    plt.title('Entropy Distribution of Files')
    plt.xlabel('Entropy Value')
    plt.ylabel('Frequency')
    plt.show()
else:
    print("Warning: No valid 'Entropy' values to plot.")

# Step 6: Plotting - File Types Distribution (Countplot)
if file_types:  # Only plot if we have data
    plt.figure(figsize=(10, 6))
    sns.countplot(x=file_types, order=pd.Series(file_types).value_counts().index)
    plt.title('File Types Distribution')
    plt.xlabel('File Type')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.show()
else:
    print("Warning: No valid 'Detected Type' values to plot.")
