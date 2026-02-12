# OCR PDF Processor

## Overview
The OCR PDF Processor is a desktop application designed to process OCR-generated JSON files from PDF documents. It provides a user-friendly interface for managing file processing, including filename generation, company folder assignment, and human confirmation.

## Features
- **Filename Generation**: Automatically generates consistent filenames based on a defined convention using data extracted from JSON files.
- **Company Folder Assignment**: Maps observed company names to canonical internal company names, ensuring organized file storage.
- **Human Confirmation**: Presents a confirmation dialog for users to verify actions such as renaming or moving files.
- **Logging**: Maintains a log of processed files, supporting both CSV and SQLite formats for easy tracking and auditing.

## Project Structure
```
ocr-pdf-processor
├── src
│   ├── main.py                # Entry point of the application
│   ├── ocr_processor.py        # Core logic for processing JSON files
│   ├── filename_generator.py    # Generates consistent filenames
│   ├── company_assigner.py      # Manages company name mappings
│   ├── log_manager.py           # Handles logging of processed files
│   ├── gui
│   │   ├── app.py              # Initializes the GUI application
│   │   └── components
│   │       ├── confirmation_dialog.py  # User confirmation dialog
│   │       └── file_list_view.py       # Displays list of files to process
│   └── utils
│       ├── json_handler.py      # Functions for loading and parsing JSON
│       └── settings.py          # Configuration settings
├── data
│   └── sample_inputs            # Sample input files for testing
├── logs                          # Directory for storing processing logs
├── tests
│   ├── test_filename_generator.py # Unit tests for filename generation
│   └── test_json_handler.py      # Unit tests for JSON handling
├── requirements.txt              # Project dependencies
├── README.md                     # Project documentation
└── .gitignore                    # Files to ignore in version control
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd ocr-pdf-processor
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Run the application:
   ```
   python src/main.py
   ```
2. Load your OCR-generated JSON files and follow the prompts in the GUI to process them.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.