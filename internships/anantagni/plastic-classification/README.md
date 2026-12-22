# Yolo_Plastic_Classification

This repository contains a version-controlled deep learning pipeline for detecting and classifying plastic waste using YOLOv5 and YOLOv8 models. Each version marks a significant milestone in improving dataset quality, training methodology, and model performance.

---

## 📂 Repository Structure

```
PlasticWasteYOLO/
├── README.md
├── Dataset_v1/
│   ├── PLASTIC/
│   └── README_v1.md
├── Dataset_v2/
│   ├── WASTE/
│   └── README_v2.md
├── Dataset_v3/
│   ├── FINAL_PLASTIC/
│   └── README_v3.md
```

---

## 🧠 Project Evolution Overview

| Version | Dataset Folder   | Model Used | Total Images | Highlights                        | F1 Curve Insight            |
| ------- | ---------------- | ---------- | ------------ | --------------------------------- | --------------------------- |
| V1      | `Plastic/`         | YOLOv8n    | 471          | Highly imbalanced dataset         | Low F1, poor generalization |
| V2      | `Waste/`    | YOLOv8s   | \~2,000      | Class-heavy on PET, lack of LDPE  | PET performs best           |
| V3      | `FINAL_PLASTIC/` | YOLOv5s    | 12,000+      | Better balance, label consistency | Overfitting signs, high F1  |

Each version has a dedicated sub-README file documenting setup, training, metrics, and visualizations.

---

## 🧪 Goals & Scope

* **Objective:** Detect and classify 7 plastic waste categories.
* **Classes:** PET, PE-HD, PE-LD, PVC, PP, PS, OTHER
* **Focus Areas:**

  * Model performance vs dataset balance
  * Evaluation using F1-confidence curves
  * Label quality and augmentation impact

---

## 📊 Performance Summary

### Observations

* **Version 3** shows best training metrics but indicates **overfitting** (F1 ≈ 1.0 at confidence = 1.0).
* **Version 1** performs poorly due to imbalance and lack of data.
* **Version 2** shows moderate improvements, especially for PET class.

### F1-Confidence Example (V3)

> The F1-Confidence Curve in version 3 illustrates ideal F1 scores for several classes, yet this perfect curve at max confidence implies the model might be memorizing rather than generalizing.

---

## 🚀 Future Directions

* [ ] Real-time detection using webcam
* [ ] Cross-validation and ensemble models
* [ ] Edge deployment (ONNX/TF Lite)
* [ ] Dataset expansion and automation scripts

---

## 📉 Versioning Philosophy

This project follows a **data-centric AI** approach where we iterate not just on code but on **dataset quality** and **training methodology**. Each version is a reflection of lessons learned and a step toward robust plastic waste detection in real-world applications.
