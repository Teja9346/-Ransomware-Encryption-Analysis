import os
import math
import binascii
import json

# Define file signatures (Magic Numbers)
FILE_SIGNATURES = {
    "pdf": "25504446",  # %PDF
    "jpg": "FFD8FF",  # JPEG image
    "png": "89504E47",  # PNG image
    "docx": "504B0304",  # DOCX (ZIP container)
    "xls": "D0CF11E0",  # Old XLS (compound file)
    "pptx": "504B0304",  # PPTX (also ZIP container)
    "gif": "47494638",  # GIF
    "zip": "504B0304",  # ZIP file
    "exe": "4D5A",  # Windows Executable (MZ)
}

# Encryption header patterns
ENCRYPTION_PATTERNS = {
    "AES": ["AESCBC", "AESGCM", "73616C74", "00010001"],
    "RSA": ["BEGIN RSA", "END RSA", "3082", "2A864886F70D010101"],
    "DES": ["DES", "1E0F57E3"],
    "Blowfish": ["BLOWFISH"],
}

# Dataset folder
DATASET_PATH = "thread files"

# Verify dataset path exists
if not os.path.exists(DATASET_PATH):
    print(f"❌ Error: Dataset folder '{DATASET_PATH}' not found.")
    exit(1)

# Function to get file header (first 16 bytes)
def get_file_signature(file_path, num_bytes=16):
    """Reads first few bytes of a file to identify its signature."""
    try:
        with open(file_path, "rb") as f:
            header = binascii.hexlify(f.read(num_bytes)).decode("utf-8").upper()
        print(f"✅ Signature read for {file_path}: {header}")  # Debug print
        return header
    except Exception as e:
        print(f"❌ Error reading {file_path}: {e}")
        return None

# Function to calculate entropy (detects randomness in encrypted files)
def calculate_entropy(file_path):
    """Calculates file entropy (higher values suggest encryption)."""
    try:
        with open(file_path, "rb") as f:
            data = f.read()
        if not data:
            print(f"⚠ Skipping empty file: {file_path}")
            return 0
        byte_counts = [0] * 256
        for byte in data:
            byte_counts[byte] += 1
        total_bytes = len(data)
        entropy = -sum(
            (count / total_bytes) * math.log2(count / total_bytes)
            for count in byte_counts if count > 0
        )
        print(f"📊 Entropy for {file_path}: {round(entropy, 3)}")  # Debug print
        return entropy
    except Exception as e:
        print(f"❌ Error calculating entropy for {file_path}: {e}")
        return None

# Function to detect encryption technique based on patterns
def detect_encryption_technique(file_signature):
    """Identifies possible encryption based on header patterns."""
    if not file_signature:
        return "Unknown"

    for algo, patterns in ENCRYPTION_PATTERNS.items():
        for pattern in patterns:
            if pattern in file_signature:
                return algo  # Return matched encryption type
    return "Unknown"

# Recursively find all files inside subdirectories
file_list = []
for root, dirs, files in os.walk(DATASET_PATH):
    for file in files:
        file_list.append(os.path.join(root, file))

if not file_list:
    print("⚠ No valid files found in dataset. Ensure the folder has valid files.")
    exit(1)

results = []

for file_path in file_list:
    file_name = os.path.basename(file_path)
    print(f"📄 Processing: {file_name}")  # Debug print

    file_signature = get_file_signature(file_path)
    entropy = calculate_entropy(file_path)

    # Determine file type based on magic number
    detected_type = "Unknown"
    for ext, magic in FILE_SIGNATURES.items():
        if file_signature and file_signature.startswith(magic):
            detected_type = ext.upper()
            break

    # Detect encryption technique if entropy is high
    encryption_technique = detect_encryption_technique(file_signature)
    if entropy and entropy > 7.5:
        encryption_technique = encryption_technique if encryption_technique != "Unknown" else "Possibly AES or RSA"

    expected_signature = FILE_SIGNATURES.get(detected_type.lower(), "Unknown")
    is_suspicious = file_signature != expected_signature

    result = {
        "File Name": file_name,
        "Detected Type": detected_type,
        "File Signature": file_signature,
        "Expected Signature": expected_signature,
        "Entropy": round(entropy, 3) if entropy else None,
        "Encryption Technique": encryption_technique,
        "Suspicious": "YES" if is_suspicious else "NO"
    }

    print(f"📌 Appending result: {result}")  # Debug print
    results.append(result)

# Save results
if results:
    output_file = "file_analysis_report.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=4)
    print(f"\n✅ Analysis Complete! Results saved in {output_file}")
else:
    print("⚠ No results to save. Check previous steps.")