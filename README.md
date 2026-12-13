# OCR PDF Processor

A Python desktop and command-line prototype for organising metadata from OCR-generated JSON documents. It currently demonstrates filename generation, company-name mapping and human confirmation using synthetic sample files. It does not perform OCR or upload documents to an external service.

## Further development and enquiries

This public repository represents an early prototype. We have since developed the tool further. If you are interested in further development, custom integrations or collaboration, please contact the [repository owner](https://github.com/isaaco1) via GitHub. For general enquiries, you can also open a GitHub issue. Please do not post confidential documents or business information in public issues.

## Current functionality

- Reads UTF-8 JSON (up to 10 MiB) and validates required metadata: `company_name`, `document_title` and `date` must be nonempty strings, each up to 1024 characters.
- Maps observed company names to configured canonical names; unmatched names become `Unknown Company`.
- Generates sanitised `.json` filenames and asks for confirmation before processing selected samples.
- Records generated filenames, timestamps and status in a local CSV audit log.

The GUI currently lists only the synthetic fixtures in `data/sample_inputs/`. It does not rename, move or write processed documents, perform PDF extraction, or support SQLite logging. These are not implemented in this prototype.

## Getting started

Requires Python 3 with Tkinter available. On some Linux distributions, install the OS package `python3-tk`. No third-party Python packages are required.

```sh
git clone https://github.com/isaaco1/OCR-PDF-Processor.git
cd OCR-PDF-Processor
python -m src.main
```

Run from the repository root. Select a synthetic sample and confirm processing. The intentionally invalid fixtures demonstrate error handling. The local CSV log is created in `logs/processed_files.csv`.

## Command-line and AI agent use

The desktop interface is optional. To obtain a read-only filename and company suggestion for an existing OCR JSON file:

```sh
python -B -m src.cli data/sample_inputs/valid_sample.json
```

The CLI returns JSON and does not write audit logs, move files or modify documents. Use `python3` where appropriate. Unlike the GUI, the CLI accepts a user-selected JSON path and does not require Tkinter. Unmatched companies require review; the bundled mapping is illustrative.

For a compatible AI agent, use [SKILL.md](SKILL.md) together with the bundled `src/` code. Run from the repository/skill root. If your agent requires a matching directory name, use `ocr-pdf-processor`. Follow its skill installation instructions.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Confidential documents

Keep real input documents, extracted data, outputs and logs outside the Git working tree. Never replace the synthetic fixtures with real records. The application does not write document contents to Python INFO logs, but generated filenames in the local audit log may still be sensitive. See [SECURITY.md](SECURITY.md) for handling guidance and limitations.

## Project layout

- `src/`: shared processing helpers, CLI and Tkinter GUI
- `data/sample_inputs/`: synthetic test fixtures only
- `tests/`: standard-library unit and regression tests
- `requirements.txt`: dependency information

## Licence

The previous README referred to MIT, but no licence file is currently included. Licensing terms should be confirmed by the repository owner before redistribution or commercial reuse.
