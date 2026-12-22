# 🔐 Week 4 - Security Authentication with Flask

This project demonstrates how to implement user authentication and authorization using **Flask** and **Flask-Login**. It includes a secure login system, dashboard access for authenticated users, and file upload functionality.

---

## 🚀 Features

- 🔑 User login/logout with session management
- 🔒 Protected dashboard for logged-in users only
- 📁 File upload functionality
- 🌐 HTML templates using Jinja2 (`index`, `login`, `dashboard`, `upload`)
- 🔄 Route redirection based on authentication state

---

## 🗂️ Project Structure

```
.
├── templates/
│   ├── dashboard.html
│   ├── index.html
│   ├── login.html
│   └── upload.html
├── app.py
├── app.yaml
├── requirements.txt
├── README.md
├── .gitignore
└── .gcloudignore
```

---

## 🛠️ Tech Stack

- **Backend:** Flask
- **Authentication:** Flask-Login
- **Deployment Ready:** App Engine configuration (`app.yaml`)

---

## ⚙️ Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/Harshit-Kandoi/projects.git
    cd "projects/internships/thoughtin/gcp-learning/Week 4 - Security authentication"
    ```

2. Create a virtual environment and activate it:
    ```bash
    python -m venv venv
    source venv/bin/activate   # On Windows: venv\Scripts\activate
    ```

3. Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Run the application:
    ```bash
    python app.py
    ```

---

## 🔐 Authentication Flow

- `@login_required` is used on sensitive routes like `/dashboard` and `/upload`.
- The `current_user.is_authenticated` property is used to show content conditionally in templates.

---

## ☁️ Deployment (Optional)

If deploying on **Google App Engine**, make sure you have the `app.yaml` configured and run:

```bash
gcloud app deploy
```

---

## 🧪 Testing the App

- Visit `http://localhost:5000/`
- Login with predefined credentials
- Access protected pages like `/dashboard` and `/upload`

---

## 📝 Notes

- This is a learning project for implementing basic security and user management in Flask.
- You can expand this with database integration for user accounts (e.g., SQLite or PostgreSQL).

---

## 📬 Contact

If you have any questions or suggestions, feel free to reach out on [LinkedIn](https://linkedin.com) or email me.