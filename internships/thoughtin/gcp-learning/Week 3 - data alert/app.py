from flask import Flask, request, render_template
from google.cloud import storage, firestore
from datetime import datetime
import os

app = Flask(__name__)

# === CONFIG ===
PROJECT_ID = "your-project-id"
BUCKET_NAME = "your-project-id.appspot.com"
COLLECTION_NAME = "user_app"

# === CLIENTS ===
storage_client = storage.Client(project=PROJECT_ID)
firestore_client = firestore.Client(project=PROJECT_ID, database="training")


# === ROUTES ===

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            return "⚠️ No file selected.", 400

        try:
            bucket = storage_client.bucket(BUCKET_NAME)
            blob = bucket.blob(file.filename)
            blob.upload_from_file(file, content_type=file.content_type)

            # Success message with navigation buttons
            return f"""
            <h3>✅ File '{file.filename}' uploaded successfully.</h3>
            <p>Metadata will be saved shortly via Pub/Sub & Cloud Function.</p>
            <br>
            <a href="/" style="padding: 10px 20px; background-color: #4285f4; color: white; text-decoration: none; border-radius: 4px;">🏠 Go to Home</a>
            &nbsp;&nbsp;
            <a href="/dashboard" style="padding: 10px 20px; background-color: #34a853; color: white; text-decoration: none; border-radius: 4px;">📄 View Dashboard</a>
            """

        except Exception as e:
            return f"❌ Error uploading file: {str(e)}", 500

    return render_template("upload.html")

@app.route("/dashboard")
def dashboard():
    try:
        docs = firestore_client.collection(COLLECTION_NAME).stream()
        files = []

        for doc in docs:
            data = doc.to_dict()
            files.append({
                "file_name": data.get("file_name"),
                "file_url": data.get("file_url"),
                "content_type": data.get("content_type"),
                "bucket_name": data.get("bucket_name"),
                "created_date": data.get("created_date"),
                "created_time": data.get("created_time")
            })

        return render_template("dashboard.html", files=files)

    except Exception as e:
        return f"❌ Error loading dashboard: {str(e)}", 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)