# Web image scraper

Collects images with Selenium to build training datasets. It was used for the plastic waste work.

## Files

| Path | What it holds |
|---|---|
| `main.py` | Scrapes Unsplash (50 images by default) |
| `extra.py` | Scrapes Pexels (25 images by default) |
| `pyproject.toml` | Dependencies |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/internships/anantagni/web-image-scraper"
pip install .
python main.py
```

Needs Python 3.10+ and Chrome. Change the search and limit at the top of each script, and check each site's terms before scraping.

## Dataset

[Visual Plastic Type Recognition Dataset](https://www.kaggle.com/datasets/harshitkandoi7850/dataset-for-visual-plastic-type-recognition) on Kaggle.

---
[← All projects](../../../README.md)
