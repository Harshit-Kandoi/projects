# PDF Generator using `pdfkit` and `wkhtmltopdf`

This project demonstrates how to convert a webpage (or local HTML) into a PDF using Python's `pdfkit` and the `wkhtmltopdf` binary tool.  
It is configured to render high-quality PDFs with custom margins, DPI, and other print settings.

---

## 📌 Features

- Convert a public HTML file into a well-formatted PDF.
- Custom PDF rendering settings (page size, margins, DPI, etc.).
- Full control over `wkhtmltopdf` options.
- Uses `pdfkit` wrapper to work with Python scripts.

---

## 🧩 Requirements

### Python Dependencies

Install the Python package:

```bash
pip install pdfkit
```
---

# System Dependency: `wkhtmltopdf`

`pdfkit` requires `wkhtmltopdf` to be installed and accessible. It is not included with the Python package.

🔗 Download wkhtmltopdf here:
https://wkhtmltopdf.org/downloads.html

After installation, locate the binary. Example for Windows:

makefile:
```
C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe
```
Use this path in the script when configuring pdfkit.
