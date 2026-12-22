# Plastic waste classification

YOLO models that detect and classify plastic waste into seven types: PET, PE-HD, PE-LD, PVC, PP, PS and other.

## Dataset versions

| Version | Folder | Model | Images | Outcome |
|---|---|---|---|---|
| 1 | `plastic/` | YOLOv8n | 471 | Imbalanced, weak results |
| 2 | `waste/` | YOLOv8s | about 2,000 | Better, strongest on PET |
| 3 | `final_plastic/` | YOLOv5s | 12,000+ | Best training scores, with signs of overfitting |

## Files

| Path | What it holds |
|---|---|
| `plastic/` | Version 1 notebook and config |
| `waste/` | Version 2 notebooks and config |
| `final_plastic/` | Version 3 notebook and config |
| `report.pptx` | Project report |

## Data

The images and trained weights are not in this repository. The image set is published as the [Visual Plastic Type Recognition Dataset](https://www.kaggle.com/datasets/harshitkandoi7850/dataset-for-visual-plastic-type-recognition) on Kaggle.

---
[← All projects](../../../README.md)
