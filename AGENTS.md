# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

This is a Python-based Interactive Invoice PDF/HTML Generator. The main application script (`invoice_generator.py`) generates:
- A static PDF invoice using `reportlab`
- An interactive HTML invoice that can be opened in a browser

The actual product code lives on the feature branch (`cursor/create-interactive-invoice-pdf-composer-1-8ecb`). The `master` branch contains only the README.

### Running the application

```bash
python3 invoice_generator.py
```

This generates `invoice.pdf` and `invoice.html` in the working directory. The HTML file can be served with any HTTP server for browser testing:

```bash
python3 -m http.server 8080
```

### Dependencies

- Python 3.12+
- `reportlab>=4.0.0` (installed via pip)
- No database, Docker, or external services required

### Notes

- The `requirements.txt` file is on the feature branch, not master. The update script guards against this by checking if the file exists before running `pip install`.
- There are no automated tests, linting, or build steps currently configured in this repository.
- Generated output files (`invoice.pdf`, `invoice.html`) should not be committed to the repository when testing locally.
