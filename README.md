\# 🎬 Movie Recommendation System



A Streamlit app that suggests 5 movies similar to the one you choose.



\*\*Live demo:\*\* https://movie-recommendation-system-4hzh7xbnzwkvffpenfanpq.streamlit.app/



!\[App screenshot](ss2.png)
!\[App screenshot](ss1.png)



\## Features

\- Top 5 similar movies with similarity scores

\- Posters from the TMDB API



\## How it works

Similarity between movies is precomputed. To keep the file small,

only the top 20 matches per movie are stored in `neighbors.pkl`.



\## Tech stack

Python, Streamlit, Pandas, NumPy, Requests



\## Run locally

1\. `pip install -r requirements.txt`

2\. Add `TMDB\_ACCESS\_TOKEN` to `.streamlit/secrets.toml`

3\. `streamlit run app.py`



\## Data

Dataset: ADD YOUR DATASET NAME



This product uses the TMDB API but is not endorsed or certified by TMDB.

