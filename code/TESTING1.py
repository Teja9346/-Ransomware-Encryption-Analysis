import unittest
import implementation2  # Import the main implementation file
import os

class TestRansomwareAnalysis(unittest.TestCase):

    def setUp(self):
        """Setup test files before running tests."""
        self.test_files = {
            "normal_text": "test_normal.txt",
            "encrypted_file": "test_encrypted.bin",
            "pdf_file": "test_sample.pdf"
        }

        # Create sample test files
        with open(self.test_files["normal_text"], "w") as f:
            f.write("This is a normal text file.")

        with open(self.test_files["encrypted_file"], "wb") as f:
            f.write(os.urandom(1024))  # Random bytes simulate encryption

        with open(self.test_files["pdf_file"], "wb") as f:
            f.write(b"%PDF-1.4 Test PDF File")  # Fake PDF header

    def tearDown(self):
        """Remove test files after tests run."""
        for file in self.test_files.values():
            if os.path.exists(file):
                os.remove(file)

    def test_entropy_calculation(self):
        """Test entropy function for encrypted vs normal file."""
        entropy_normal = implementation2.calculate_entropy(self.test_files["normal_text"])
        entropy_encrypted = implementation2.calculate_entropy(self.test_files["encrypted_file"])
        
        self.assertLess(entropy_normal, 5, "Normal text file should have low entropy")
        self.assertGreater(entropy_encrypted, 7.5, "Encrypted file should have high entropy")

    def test_file_signature_extraction(self):
        """Test file signature extraction for PDF file."""
        file_signature = implementation2.get_file_signature(self.test_files["pdf_file"])
        self.assertTrue(file_signature.startswith("25504446"), "PDF file should have correct signature")

    def test_encryption_detection(self):
        """Test detection of encryption patterns."""
        encrypted_signature = "3082"  # Example RSA encrypted header
        detected_encryption = implementation2.detect_encryption_technique(encrypted_signature)
        self.assertEqual(detected_encryption, "RSA", "Should detect RSA encryption")

if __name__ == '__main__':
    unittest.main()



class TestFunctional(unittest.TestCase):

    def test_encryption_analysis(self):
        """Test full encryption analysis pipeline."""
        test_file = "test_encrypted.bin"
        with open(test_file, "wb") as f:
            f.write(os.urandom(2048))  # Encrypted-like random data

        file_signature = implementation2.get_file_signature(test_file)
        entropy_value = implementation2.calculate_entropy(test_file)
        encryption_detected = implementation2.detect_encryption_technique(file_signature)

        self.assertGreater(entropy_value, 7.5, "High entropy should indicate encryption")
        self.assertNotEqual(encryption_detected, "Unknown", "An encryption type should be detected")

        os.remove(test_file)  # Cleanup

if __name__ == '__main__':
    unittest.main()
