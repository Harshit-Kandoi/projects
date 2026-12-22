# 🧾 PDF Generator and Logger Web App

This is a Flask-based web application that allows users to generate PDFs from HTML content and automatically log metadata about the generated PDFs in a CSV file. It includes support for file uploads, rendering HTML templates, and saving logs.

---

## 📁 Project Structure

```
APP/
│
├── logs/
│   └── pdf_log.csv                # Logs of all generated PDFs
│
├── Static/pdf/
│   └── output.pdf                 # Default/generated PDF
│   └── outputed.pdf              # Alternate output
│   └── trial_074090.pdf          # Example generated PDF
│   └── yoo_a612dc.pdf            # Another sample
│
├── templates/
│   └── index.html                # Main HTML template for the form
│
├── app.py                        # Main Flask server file
├── utils.py                      # Utility functions for PDF generation and logging
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker image definition
├── .dockerignore                 # Ignore files for Docker build
├── .gitignore                    # Ignore files for Git
└── README.md                     # Project documentation
```

---

## 🔧 Features

* Upload and render HTML templates as PDFs.
* Log each generated PDF with metadata (timestamp, filename, etc.).
* Save PDF files to `Static/pdf/` and logs to `logs/pdf_log.csv`.
* Docker-ready for containerized deployment.

---

## 🚀 How to Run

### ✅ 1. Run Locally (Without Docker)

```bash
# 1. Set up virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run Flask app
python app.py
```

Visit: `http://127.0.0.1:5000`

---

### 🐳 2. Run With Docker

#### Step 1: Build Docker Image

```bash
docker build -t pdf-generator-app .
```

#### Step 2: Run Docker Container

```bash
docker run -p 5000:5000 pdf-generator-app
```

Visit: `http://localhost:5000`

---

## ⚠️ Known Issue: File Persistence in Docker

When running via Docker, files generated (PDFs in `Static/pdf/` and logs in `logs/`) do **not** appear in your local project folder. This is because the Docker container runs in an isolated filesystem by default.

### ✅ Solution: Use Docker Volume Mapping

To persist and access files generated inside the container, run it like this:

```bash
docker run -p 5000:5000 \
  -v ${PWD}/Static/pdf:/app/Static/pdf \
  -v ${PWD}/logs:/app/logs \
  pdf-generator-app
```

> 💡 Replace `${PWD}` with your actual absolute path on Windows if needed.

---

## 🧠 How It Works

### `app.py`

* Sets up Flask routes and handles user requests.
* Calls utility functions to generate PDFs and log data.

### `utils.py`

* Contains:

  * `generate_pdf()`: Converts HTML to PDF and saves to `Static/pdf/`
  * `log_pdf_generation()`: Appends metadata to `logs/pdf_log.csv`

### `templates/index.html`

* HTML form for entering data or uploading HTML content.
* Uses Jinja2 templating to dynamically fill content.

---

## 📄 .gitignore

```
__pycache__/
*.pyc
venv/
.env
Static/pdf/*.pdf
logs/pdf_log.csv
```

> Ensures no temporary, virtualenv, or generated files are pushed to Git.

---

## 🐋 .dockerignore

```
__pycache__/
*.pyc
venv/
.env
.git/
.gitignore
*.pdf
```

> Keeps the Docker image clean by excluding unnecessary files from build context.

---

## 📬 Contact

If you face issues or want to contribute, feel free to open an issue or a pull request.