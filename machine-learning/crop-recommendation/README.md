# Crop recommendation

Suggests a crop from soil and weather readings: nitrogen, phosphorus, potassium, temperature, humidity, pH and rainfall. It uses K-means clustering behind a FastAPI web app.

## How it works

- The readings are scaled with `StandardScaler`.
- K-means groups similar growing conditions.
- `POST /predict` returns a suggestion for new readings.

## Files

| Path | What it holds |
|---|---|
| `app.py` | FastAPI app |
| `farm.ipynb` | Exploration and model training |
| `farmer.csv` | Training data |
| `models/` | Saved model and scaler |
| `templates/` | Web form |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/machine-learning/crop-recommendation"
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:10000.

---
[← All projects](../../README.md)
