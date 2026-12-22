# Titanic survival

Predicts who survived the Titanic with a decision tree, including feature selection and hyperparameter search.

## What it covers

- Label encoding and scaling.
- Feature ranking with mutual information and chi-square.
- `GridSearchCV` and 10-fold cross-validation.

## A caveat on the score

The notebook scores close to 100% because it uses `tested.csv`, where survival follows directly from the passenger's sex. Treat it as practice with the workflow, not as a real accuracy figure.

## Files

| Path | What it holds |
|---|---|
| `Titanic.ipynb` | Analysis and model |
| `tested.csv` | Data |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/machine-learning/titanic"
pip install pandas numpy scikit-learn jupyter
jupyter notebook Titanic.ipynb
```

The notebook reads the data from a local Windows path. Change it to `tested.csv` first.

---
[← All projects](../../README.md)
