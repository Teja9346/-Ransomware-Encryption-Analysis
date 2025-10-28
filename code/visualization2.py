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

# Step 3: Extract 'Entropy', 'Detected Type', and 'Suspicious' safely, handle missing or invalid data
entropy_values = [file.get('Entropy') for file in data if file.get('Entropy') is not None]
file_types = [file.get('Detected Type', 'Unknown') for file in data if file.get('Detected Type') is not None]
suspicious_values = [file.get('Suspicious', 'No') for file in data if file.get('Suspicious') is not None]

# Step 4: Check if the lists are populated
if not entropy_values or not file_types:
    print("Warning: The 'Entropy' or 'Detected Type' data is missing or empty. Check your data.")
else:
    print("First 5 entropy values:", entropy_values[:5])
    print("First 5 file types:", file_types[:5])
    print("First 5 suspicious values:", suspicious_values[:5])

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

# Step 7: Plotting - Suspicious vs Non-Suspicious Files (Countplot)
if suspicious_values:  # Only plot if we have data
    plt.figure(figsize=(10, 6))
    sns.countplot(x=suspicious_values, order=pd.Series(suspicious_values).value_counts().index)
    plt.title('Suspicious vs Non-Suspicious Files')
    plt.xlabel('Suspicion Status')
    plt.ylabel('Count')
    plt.show()
else:
    print("Warning: No valid 'Suspicious' values to plot.")

# Step 8: Plotting - Entropy vs Suspicion (Boxplot)
if entropy_values and suspicious_values:  # Only plot if we have both entropy and suspicion data
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=suspicious_values, y=entropy_values)
    plt.title('Entropy vs Suspicion')
    plt.xlabel('Suspicion Status')
    plt.ylabel('Entropy Value')
    plt.show()
else:
    print("Warning: No valid data for 'Entropy' or 'Suspicion' values to plot.")

# Step 9: Plotting - File Signature Mismatch vs Entropy (Scatter Plot)
file_signatures = [file.get('File Signature', '') for file in data]
expected_signatures = [file.get('Expected Signature', '') for file in data]

# Create a binary mismatch column (1 for mismatch, 0 for match)
signature_mismatch = [1 if fs != es else 0 for fs, es in zip(file_signatures, expected_signatures)]

if signature_mismatch and entropy_values:  # Only plot if we have both mismatch and entropy data
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x=signature_mismatch, y=entropy_values)
    plt.title('File Signature Mismatch vs Entropy')
    plt.xlabel('Signature Mismatch (1 = Mismatch, 0 = Match)')
    plt.ylabel('Entropy Value')
    plt.show()
else:
    print("Warning: No valid data for 'Signature Mismatch' or 'Entropy' values to plot.")

# Step 10: Plotting - Entropy Distribution by File Type (Boxplot)
if entropy_values and file_types:  # Only plot if we have both entropy and file type data
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=file_types, y=entropy_values)
    plt.title('Entropy Distribution by File Type')
    plt.xlabel('File Type')
    plt.ylabel('Entropy Value')
    plt.xticks(rotation=45)
    plt.show()
else:
    print("Warning: No valid data for 'Entropy' or 'File Type' values to plot.")
