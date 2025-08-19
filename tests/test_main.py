import unittest
import os
import sys

# Add the parent directory to the path so we can import main
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import extract_text

class TestFileComparator(unittest.TestCase):

    def test_extract_text_from_txt(self):
        """Tests text extraction from a .txt file."""
        text = extract_text('tests/test1_A.txt')
        self.assertEqual(text, "Hello world.\nThis is a test file.")

    def test_txt_files_are_different(self):
        """Tests that two different txt files produce different text."""
        text_a = extract_text('tests/test1_A.txt')
        text_b = extract_text('tests/test1_B.txt')
        self.assertNotEqual(text_a, text_b)

    def test_txt_files_are_identical(self):
        """Tests that two identical txt files produce the same text."""
        text_a = extract_text('tests/test2_A.txt')
        text_b = extract_text('tests/test2_B.txt')
        self.assertEqual(text_a, text_b)

    def test_csv_files_are_different(self):
        """Tests that two different csv files produce different text."""
        text_a = extract_text('tests/test3_A.csv')
        text_b = extract_text('tests/test3_B.csv')
        self.assertNotEqual(text_a, text_b)

    def test_excel_files_are_different(self):
        """Tests that two different excel files produce different text."""
        text_a = extract_text('tests/test4_A.xlsx')
        text_b = extract_text('tests/test4_B.xlsx')
        self.assertNotEqual(text_a, text_b)

    def test_extract_text_from_docx(self):
        """Tests text extraction from a .docx file."""
        text = extract_text('tests/test5_A.docx')
        self.assertEqual(text, "This is a docx test file.")

    def test_docx_files_are_different(self):
        """Tests that two different docx files produce different text."""
        text_a = extract_text('tests/test5_A.docx')
        text_b = extract_text('tests/test5_B.docx')
        self.assertNotEqual(text_a, text_b)

    def test_docx_files_are_identical(self):
        """Tests that two identical docx files produce the same text."""
        text_a = extract_text('tests/test5_A.docx')
        text_b = extract_text('tests/test5_C.docx')
        self.assertEqual(text_a, text_b)

if __name__ == '__main__':
    unittest.main()
