from google.cloud import storage
from google.cloud import firestore
from datetime import datetime
import os
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "CHANGE_ME"
login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)

# Dummy user database
USERS = {
    "admin": {"password": "CHANGE_ME"},
    "harshit": {"password": "CHANGE_ME"}
}

class User(UserMixin):
    def __init__(self, username):
        self.id = username

@login_manager.user_loader
def load_user(user_id):
    if user_id in USERS:
        return User(user_id)
    return None

# === CONFIG ===
PROJECT_ID = "your-project-id"
BUCKET_NAME = "your-project-id.appspot.com"
COLLECTION_NAME = "user_app"

# === CLIENTS ===
storage_client = storage.Client(project=PROJECT_ID)
firestore_client = firestore.Client(project=PROJECT_ID, database="training")


# === ROUTES ===

from flask import session, redirect, url_for, render_template

@app.route("/")
def home():
    if current_user.is_authenticated:
        return render_template("index.html", user_name=current_user.id, user_authenticated=True)
    else:
        return render_template("index.html", user_name="Guest", user_authenticated=False)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = USERS.get(username)
        if user and user["password"] == password:
            login_user(User(username))
            return redirect(url_for("home"))
        else:
            return "❌ Invalid credentials", 401

    return render_template("login.html")

@app.route('/login/callback')
def callback():
    # Your OAuth2 logic here
    # login_user(user)
    return redirect(url_for('home'))  # Make sure 'home' exists!
    print("User logged in successfully")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

@app.route("/upload", methods=["GET", "POST"])
@login_required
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
            return "❌ Something went wrong during upload.", 500

    return render_template("upload.html")

@app.route("/dashboard")
@login_required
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