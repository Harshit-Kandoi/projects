# House price prediction

Predicts median house values from the classic Boston housing data, comparing linear regression, a decision tree and a random forest.

## What it covers

- Stratified train and test split.
- Imputation and scaling in a scikit-learn pipeline.
- 10-fold cross-validation to compare models.
- Saved model (`House.joblib`).

## Files

| Path | What it holds |
|---|---|
| `house sale prediction/house_prediction.ipynb` | The whole workflow |
| `house sale prediction/data.csv` | Data |
| `house sale prediction/housing.names` | Column descriptions |
| `house sale prediction/outputs from different models.txt` | Scores per model |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/machine-learning/house-price-prediction/house sale prediction"
pip install numpy pandas matplotlib scikit-learn joblib jupyter
jupyter notebook house_prediction.ipynb
```

The notebook reads the data from a local Windows path. Change it to `data.csv` first.

---
[← All projects](../../README.md)
