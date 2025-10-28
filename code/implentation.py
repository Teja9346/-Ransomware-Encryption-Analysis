import os
import hashlib
import magic
import json

def get_file_signature(file_path, num_bytes=16):
    """Extracts the file signature (first num_bytes of the file)."""
    try:
        with open(file_path, 'rb') as f:
            return f.read(num_bytes).hex().upper()
    except Exception as e:
        return "ERROR"

def get_entropy(data):
    """Calculates Shannon entropy of a given data."""
    if not data:
        return 0
    entropy = 0
    for x in range(256):
        p_x = data.count(bytes([x])) / len(data)
        if p_x > 0:
            entropy -= p_x * (p_x.bit_length())
    return round(entropy, 3)

def detect_encryption(entropy):
    """Determines encryption technique based on entropy."""
    if entropy > 7.5:
        return "Possibly AES or RSA"
    return "None"

# Known file signatures (Add more if needed)
FILE_SIGNATURES = {
    "25504446": "PDF",
    "FFD8FF": "JPG",
    "89504E47": "PNG",
    "47494638": "GIF",
    "504B0304": "ZIP",
    "1F8B08": "GZIP",
    "3C21444F43": "HTML",
    "EFBBBF": "TXT"
}

def detect_file_type(signature):
    """Returns file type based on known signatures."""
    for sig, ftype in FILE_SIGNATURES.items():
        if signature.startswith(sig):
            return ftype, sig
    return "Unknown", "Unknown"

def analyze_file(file_path):
    """Analyzes a file and returns its properties."""
    signature = get_file_signature(file_path)
    detected_type, expected_sig = detect_file_type(signature)
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
    except:
        content = b""
    entropy = get_entropy(content)
    encryption_technique = detect_encryption(entropy)
    suspicious = "YES" if encryption_technique != "None" or detected_type == "Unknown" else "NO"
    return {
        "File Name": os.path.basename(file_path),
        "Detected Type": detected_type,
        "File Signature": signature,
        "Expected Signature": expected_sig,
        "Entropy": entropy,
        "Encryption Technique": encryption_technique,
        "Suspicious": suspicious
    }

def main(directory):
    """Processes all files in a given directory."""
    results = []
    for root, _, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            results.append(analyze_file(file_path))
    with open("file_analysis.json", "w") as f:
        json.dump(results, f, indent=4)
    print("Analysis completed! Results saved in file_analysis.json")

if __name__ == "__main__":
    directory = input("Enter directory to scan: ")
    main(directory)
