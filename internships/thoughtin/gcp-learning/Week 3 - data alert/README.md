# 📊 GCP Data Alert: Flask App with File Upload, Firestore, and Dashboard

This project demonstrates:

1. A Flask web app with UI and API
2. File upload to Google Cloud Storage
3. File metadata storage in Firestore
4. Dashboard to view uploaded file metadata
5. Deployment to Google App Engine (Standard)

---

## 📁 Project Structure

├── app.py                # Main Flask application
├── app.yaml              # GCP deployment config
├── requirements.txt      # Python dependencies
├── .gitignore            # Files to ignore in Git
├── templates/
│   ├── index.html        # Homepage
│   ├── upload.html       # File upload form
│   └── dashboard.html    # File metadata dashboard
├── temp/                 # (Optional) Virtual environment directory

---

## 🚀 Features

### `/`
- Homepage with navigation

### `/upload`
- Upload a file to your GCS bucket using a simple form
- On success, file metadata is stored in Firestore

### `/dashboard`
- Displays a table of uploaded files and their metadata (name, URL, type, bucket, date, time)

---

## 🛠️ Setup Instructions

### 1. Create and Activate Virtual Environment

```bash
python -m venv temp
# On Windows:
temp\Scripts\activate
# On Mac/Linux:
source temp/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up Google Cloud Credentials
- Place your service account key in the root directory (e.g., `your-service-key.json`)
- In `app.py`, set:

```python
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "your-service-key.json"
```

- Update the bucket name if needed:
```python
BUCKET_NAME = "your-bucket-name"
```

---

## 🌩️ Deploying to Google App Engine

### 1. Deploy with:
```bash
gcloud app deploy
```

### 2. Open App in Browser:
```bash
gcloud app browse
```

---

## 🔁 Updating Your App on GCP

Make your changes, then redeploy:
```bash
gcloud app deploy
```
