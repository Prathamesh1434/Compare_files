import os
import pandas as pd
import PyPDF2
from pptx import Presentation
import argparse
import openpyxl
import difflib
import docx

def extract_text_from_txt(filepath):
    """Extracts text from a .txt file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read().strip()

def extract_text_from_csv(filepath):
    """Extracts text from a .csv file."""
    df = pd.read_csv(filepath)
    return df.to_string()

def extract_text_from_excel(filepath):
    """Extracts text from an .xlsx file."""
    df = pd.read_excel(filepath, sheet_name=None)
    text = ""
    for sheet_name, sheet_df in df.items():
        text += f"--- Sheet: {sheet_name} ---\n"
        text += sheet_df.to_string() + "\n\n"
    return text

def extract_text_from_pdf(filepath):
    """Extracts text from a .pdf file."""
    text = ""
    with open(filepath, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_pptx(filepath):
    """Extracts text from a .pptx file."""
    text = ""
    pres = Presentation(filepath)
    for slide in pres.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text

def extract_text_from_docx(filepath):
    """Extracts text from a .docx file."""
    doc = docx.Document(filepath)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def extract_text(filepath):
    """Extracts text from a file, calling the appropriate function based on extension."""
    _, extension = os.path.splitext(filepath)
    extension = extension.lower()

    if extension == '.txt':
        return extract_text_from_txt(filepath)
    elif extension == '.csv':
        return extract_text_from_csv(filepath)
    elif extension in ['.xls', '.xlsx']:
        return extract_text_from_excel(filepath)
    elif extension == '.pdf':
        return extract_text_from_pdf(filepath)
    elif extension == '.pptx':
        return extract_text_from_pptx(filepath)
    elif extension == '.docx':
        return extract_text_from_docx(filepath)
    else:
        raise ValueError(f"Unsupported file type: {extension}")

def compare_files(file1_path, file2_path):
    """Compares two files by extracting their text and printing a diff."""
    print(f"Comparing '{file1_path}' and '{file2_path}'...\n")

    try:
        text1 = extract_text(file1_path)
        text2 = extract_text(file2_path)
    except Exception as e:
        print(f"Error extracting text: {e}")
        return

    if text1 == text2:
        print("Files are identical.")
    else:
        print("Files are different. See diff below:\n")
        diff = difflib.unified_diff(
            text1.splitlines(keepends=True),
            text2.splitlines(keepends=True),
            fromfile=file1_path,
            tofile=file2_path,
        )
        for line in diff:
            print(line, end="")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare two files.")
    parser.add_argument("file1", help="The first file to compare.")
    parser.add_argument("file2", help="The second file to compare.")
    args = parser.parse_args()

    if not os.path.exists(args.file1):
        print(f"Error: File not found at '{args.file1}'")
    elif not os.path.exists(args.file2):
        print(f"Error: File not found at '{args.file2}'")
    else:
        compare_files(args.file1, args.file2)
