# Handling confidential documents

- Keep real OCR input, extracted JSON, PDFs, output and logs outside the Git working tree whenever possible. The ignore rules are a safety net, not a security boundary: already tracked files, explicit force-adds and unrecognised file extensions can still be committed.
- The three tracked sample inputs are synthetic fixtures only. Never replace them with real document data. Review staged changes before every push.
- The application logs only fixed messages through Python logging; its local CSV audit log still contains generated filenames and timestamps, which may be sensitive. Restrict access to the log and remove it according to your retention requirements.
- OCR JSON must be UTF-8, no larger than 10 MiB, and contain nonempty string metadata fields `company_name`, `document_title` and `date` (each up to 1024 characters). Incomplete records are rejected for manual correction rather than marked as successfully processed. These checks do not establish that OCR content is accurate.
- The CLI produces read-only suggestions and does not write audit logs. Run with `python -B -m src.cli` to avoid bytecode cache writes. Treat output as potentially sensitive metadata and never use unreviewed names as destination paths.
- The current application requires no third-party Python packages. Tkinter is part of the standard library but may require a separate OS package on Linux.
- To run the standard-library tests from the repository root: `python -m unittest discover -s tests -v`.
- Enable GitHub secret scanning and push protection where available. If a secret is accidentally published, revoke or rotate it promptly; removing a file from the latest commit does not remove historical copies.
