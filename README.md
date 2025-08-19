# File Comparison Tool

This is a simple command-line tool to compare the text content of two files. It supports various file formats and provides a diff of the extracted text.

## Supported File Types

- .txt
- .csv
- .xlsx
- .pdf
- .pptx
- .docx

## Installation

1.  Clone the repository.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To compare two files, run the following command:

```bash
python main.py <file1> <file2>
```

Replace `<file1>` and `<file2>` with the paths to the files you want to compare.

## Running Tests

To run the test suite, execute the following command from the root of the repository:

```bash
python -m unittest discover
```
