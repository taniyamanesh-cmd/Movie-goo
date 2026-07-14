# Movie Goo

A simple Streamlit app to browse and get movie recommendations across languages and eras.

## Run locally

1. Create and activate a Python virtual environment:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install streamlit
```

3. Run the app:

```powershell
py -3 -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Notes
- Poster images (if any) should go in a `posters/` folder.
- Trailers are YouTube links stored inside `app.py`.# Movie Goo

Simple Streamlit app that recommends movies by genre and era.

Quick start

1. Create a virtual environment (recommended):

```bash
python -m venv .venv
.
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

Notes

- The app is implemented using Streamlit in `app.py`.
- Optional: integrate with TMDB API to fetch live movie data (requires an API key).
