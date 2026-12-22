# Local GCP emulator

A file-upload workflow that runs entirely on your machine, using the Firestore and Pub/Sub emulators in place of the cloud services.

## Flow

- A file is uploaded through a Flask page into a local folder.
- Its details are published to a Pub/Sub topic.
- A listener reads the message and stores it in Firestore.
- A dashboard lists the files and links to them.

## Files

| Path | What it holds |
|---|---|
| `main.py` | Web app, publisher and listener |
| `setup_pubsub_clean.py` | Creates the topic and subscription |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/internships/thoughtin/local-gcp-emulator"
pip install -r requirements.txt
# in two other terminals:
gcloud emulators firestore start --host-port=localhost:8080
gcloud beta emulators pubsub start --host-port=localhost:8085
# then:
export PUBSUB_EMULATOR_HOST=localhost:8085
python setup_pubsub_clean.py
python main.py
```

Then open http://127.0.0.1:5000.

---
[← All projects](../../../README.md)
