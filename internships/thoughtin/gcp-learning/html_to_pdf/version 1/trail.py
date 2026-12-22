import pdfkit

# Path to local HTML file
url = "https://github.com/nishant-Tiwari24/roadmap/blob/main/comeback.md"
# file_path = r"https://github.com/nishant-Tiwari24/roadmap/blob/main/comeback.md"

# Path to wkhtmltopdf executable
path_to_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_to_wkhtmltopdf)

# PDF rendering options
options = {
    'page-size': 'A4',
    'margin-top': '10mm',
    'margin-right': '10mm',
    'margin-bottom': '10mm',
    'margin-left': '10mm',
    'encoding': "UTF-8",
    'dpi': 300,
    'zoom': '1.0',
    'enable-local-file-access': '',
    'print-media-type': '',
    'no-outline': None,
}

# Convert local HTML to PDF
pdfkit.from_url(url, "comeback.pdf", configuration=config, options=options)
# pdfkit.from_file(file_path, "comeback.pdf", configuration=config, options=options)

print("PDF generated successfully from file as 'comeback.pdf'")
