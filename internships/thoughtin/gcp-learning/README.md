# ☁️ GCP-Learning Repository

This repository documents my journey of exploring and building projects on **Google Cloud Platform (GCP)**, one week at a time.

Each folder contains a specific Proof of Concept (POC) built using Python, Flask, and various GCP services like App Engine, Cloud Storage, Firestore, and Pub/Sub.

---

## 📚 Weekly Breakdown

### ✅ Week 1 - Hello World
- **Objective**: Basic Flask App setup and deployment
- **Features**: 
  - REST API endpoint at `/api/hello`
  - HTML frontend displaying fetched message
  - Deployment-ready for GCP App Engine
  - Auto-scaling enabled with minimal configuration
- **Technologies**: Flask, Google App Engine, Docker support
- **Learning**: Basic GCP deployment, Flask routing, containerization

### ✅ Week 2 - Cloud GCP: File Upload
- **Objective**: File upload functionality with Cloud Storage
- **Features**:
  - File upload form to Google Cloud Storage
  - Enhanced Flask app with multiple routes
  - Service account integration
  - Cloud Storage bucket management
- **Technologies**: Flask, Google Cloud Storage, Google App Engine
- **Learning**: Cloud Storage integration, file handling, service accounts

### ✅ Week 3 - Data Alert: File Upload with Dashboard
- **Objective**: Complete file management system with metadata tracking
- **Features**:
  - File upload to Google Cloud Storage
  - File metadata storage in Firestore
  - Dashboard to view uploaded file metadata
  - Complete CRUD operations for file management
- **Technologies**: Flask, Google Cloud Storage, Firestore, Google App Engine
- **Learning**: Database integration, metadata management, dashboard development

### ✅ Local GCP: Complete Local Development Environment
- **Objective**: Full local GCP workflow simulation with Pub/Sub & Firestore
- **Features**:
  - Upload files to local folder (`local_bucket`)
  - Auto-detect and publish file metadata to local Pub/Sub topic
  - Pull messages and save metadata into Firestore emulator
  - View uploaded file metadata on Flask dashboard
  - Access uploaded files through direct file links
  - Local Pub/Sub and Firestore emulators
  - Event-driven architecture simulation
- **Technologies**: Pub/Sub Emulator, Firestore Emulator, Flask, Local File System
- **Learning**: Local development with GCP services, event-driven architecture, emulator usage

---

## 🧰 Technologies Used

- **Python 3.9+**
- **Flask** - Web framework
- **Google App Engine** - Cloud hosting platform
- **Google Cloud Storage** - File storage service
- **Firestore** - NoSQL database
- **Pub/Sub** - Message queuing service
- **Gunicorn** - WSGI server
- **HTML/Jinja Templates** - Frontend templating
- **Docker** - Containerization (Week 1)
- **Local Emulators** - Local development tools

---

## 🚀 Quick Start Guide

### Prerequisites
- [Google Cloud SDK](https://cloud.google.com/sdk/docs/install)
- Python 3.9+
- Git

### For Cloud Deployments
```bash
# Navigate to any week folder
cd "Week X - [Name]"

# Install dependencies
pip install -r requirements.txt

# Deploy to App Engine
gcloud app deploy

# Open the deployed app
gcloud app browse
```

### For Local Development (Local GCP)
```bash
# Start emulators
gcloud beta emulators firestore start --host-port=localhost:8080
gcloud beta emulators pubsub start --host-port=localhost:8085

# Set environment variables
export GOOGLE_CLOUD_PROJECT=my-local-project
export FIRESTORE_EMULATOR_HOST=localhost:8080
export PUBSUB_EMULATOR_HOST=localhost:8085

# Run the application
python main.py
```

---

## 📁 Repository Structure

```
GCP-learning/
├── Week 1 - Hello World/          # Basic Flask deployment
├── Week 2 - Cloud GCP/            # File upload with Cloud Storage
├── Week 3 - data alert/           # File management with dashboard
├── local-gcp/                     # Complete local development environment
└── README.md                      # This file
```

---

## 🎯 Learning Progression

1. **Week 1**: Foundation - Basic Flask app deployment
2. **Week 2**: Storage - File upload and Cloud Storage integration
3. **Week 3 - Data Alert**: Database - Firestore integration and metadata management
4. **Local GCP**: Complete - Full local development environment with Pub/Sub & Firestore

Each week builds upon the previous, introducing new GCP services and concepts while maintaining practical, deployable applications.

---

## 🔧 Development Tips

- Each week folder is self-contained with its own `requirements.txt`
- Use virtual environments for each project
- Service account keys should be kept secure and not committed to Git
- Local emulators are great for development without GCP billing
- Check individual README files in each folder for detailed setup instructions

---

⭐ **Feel free to star the repo and follow for more GCP experiments every week!**

**Made with ❤️ by Harshit Kandoi**
