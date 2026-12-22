import pdfkit
import platform
import os
import csv
from datetime import datetime

# Detect OS and set wkhtmltopdf path accordingly
if platform.system() == "Windows":
    # Change this to the path where wkhtmltopdf is installed on your Windows machine
    WKHTMLTOPDF_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
else:
    WKHTMLTOPDF_PATH = "/usr/bin/wkhtmltopdf"

# Check if the file exists before passing it
if not os.path.exists(WKHTMLTOPDF_PATH):
    raise FileNotFoundError(f"wkhtmltopdf not found at: {WKHTMLTOPDF_PATH}")

config = pdfkit.configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)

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

LOG_FOLDER = 'logs'
LOG_FILE = os.path.join(LOG_FOLDER, 'pdf_log.csv')
os.makedirs(LOG_FOLDER, exist_ok=True)

def convert_url_to_pdf(url, output_path):
    pdfkit.from_url(url, output_path, configuration=config, options=options)


def convert_file_to_pdf(html_path, output_path):
    pdfkit.from_file(html_path, output_path, configuration=config, options=options)

def log_pdf_generation(filename, source_type, source_input, download_link):
    headers = ['filename', 'source_type', 'source_input', 'download_link', 'timestamp']
    new_row = [filename, source_type, source_input, download_link, datetime.now().isoformat()]

    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(headers)
        writer.writerow(new_row)