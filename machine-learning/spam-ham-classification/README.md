# Spam and ham classification

Labels a message as spam or not (ham), using the SMS Spam Collection dataset and a small Flask app.

## How it works

- Cleans the text and builds a bag-of-words.
- Compares Bernoulli, Multinomial and Gaussian naive Bayes.
- The web app uses the Bernoulli model.

## Files

| Path | What it holds |
|---|---|
| `main email pro/email_project.ipynb` | Cleaning, training and comparison |
| `main email pro/app.py` | Flask app |
| `main email pro/models/` | Saved vectoriser and models |
| `main email pro/SMSSpamCollection.txt` | Data |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/machine-learning/spam-ham-classification/main email pro"
pip install flask joblib scikit-learn numpy
python app.py
```

Then open http://127.0.0.1:5000.

---
[← All projects](../../README.md)
