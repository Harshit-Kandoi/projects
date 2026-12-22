from flask import Flask, render_template, request, redirect, url_for
import os
import uuid
import pandas as pd
from utils import convert_url_to_pdf, convert_file_to_pdf, log_pdf_generation, LOG_FILE

app = Flask(__name__)

# Folder to save generated PDFs
PDF_OUTPUT_FOLDER = os.path.join('static', 'pdf')
os.makedirs(PDF_OUTPUT_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    url = request.form.get('url')
    html_file = request.files.get('html_file')
    filename_input = request.form.get('filename', 'output')

    # Clean and create unique filename
    safe_filename = "".join(c for c in filename_input if c.isalnum() or c in (' ', '_', '-')).rstrip()
    unique_id = uuid.uuid4().hex[:6]
    final_filename = f"{safe_filename}_{unique_id}.pdf"
    output_path = os.path.join(PDF_OUTPUT_FOLDER, final_filename)

    try:
        if url:
            convert_url_to_pdf(url, output_path)
        elif html_file:
            input_path = os.path.join(PDF_OUTPUT_FOLDER, html_file.filename)
            html_file.save(input_path)
            convert_file_to_pdf(input_path, output_path)
            os.remove(input_path)
        else:
            return "No valid input provided.", 400
    except Exception as e:
        return f"Error during conversion: {str(e)}", 500

    # Generate download URL
    pdf_url = url_for('static', filename=f'pdf/{final_filename}')

    # ✅ Log the operation BEFORE returning
    log_pdf_generation(
        filename=final_filename,
        source_type='url' if url else 'file',
        source_input=url if url else html_file.filename,
        download_link=pdf_url
    )

    return render_template('download.html', pdf_url=pdf_url)

@app.route('/logs')
def show_logs():
    if os.path.exists(LOG_FILE):
        df = pd.read_csv(LOG_FILE)
        return render_template('logs.html', table=df.to_dict(orient='records'))
    else:
        return "No logs yet."

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
