# Movie recommender

Pick a film and get five similar ones, with posters. Content-based filtering on the TMDB 5000 dataset, served with Streamlit.

## How it works

- Combines genres, keywords, cast, director and overview into one tag string per film.
- Stems the words and turns them into count vectors.
- Ranks films by cosine similarity.
- Fetches posters from the TMDB API.

## Files

| Path | What it holds |
|---|---|
| `app.py` | Streamlit app |
| `movie.ipynb` | Builds the model |
| `movie_dict.pkl, similarity.pkl` | Prepared model files |
| `tmdb_5000_*.csv` | Source data |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/machine-learning/movie-recommender"
pip install -r requirements.txt
streamlit run app.py
```

Posters need a TMDB API key in `app.py`.

---
[← All projects](../../README.md)
