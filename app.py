import requests
import streamlit as st
import pickle

# Page configuration
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
neighbors = pickle.load(open('neighbors.pkl', 'rb'))

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
retry = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retry))

@st.cache_data(ttl=86400)
def get_poster_url(movie_name, movie_id=None):
    # No try/except here: errors are raised, so they are NOT cached
    headers = {
        "Authorization": f"Bearer {st.secrets['TMDB_ACCESS_TOKEN']}",
        "accept": "application/json"
    }

    if movie_id is not None:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}"
        params = {}
    else:
        url = "https://api.themoviedb.org/3/search/movie"
        params = {"query": movie_name}

    response = session.get(url, headers=headers, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    results = [data] if movie_id is not None else data.get("results", [])

    # Take the first result that actually has a poster
    for movie in results:
        if movie.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500" + movie["poster_path"]

    return None

def fetch_poster(movie_name):
    row = movies[movies['title'] == movie_name].iloc[0]
    movie_id = row.get('movie_id', row.get('id'))
    if movie_id is not None:
        movie_id = int(movie_id)

    try:
        return get_poster_url(movie_name, movie_id)
    except requests.exceptions.RequestException as e:
        st.warning(f"{type(e).__name__}: {e}")
        return None
# Heading
st.title("🎬 Movie Recommendation System")
st.markdown("### Discover your next favourite movie!")

st.divider()

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Choose a movie:",
    movie_list
)

def recommend(movie):
    movie_index = movies['title'].tolist().index(movie)

    return [
        (movies.iloc[i]['title'], score)
        for i, score in neighbors[movie_index][:5]
    ]

if st.button("🍿 Recommend Movies", use_container_width=True):

    recommendations = recommend(selected_movie)

    st.subheader("Movies you might enjoy")

    cols = st.columns(5)

    for i, (title, score) in enumerate(recommendations):

        with cols[i]:

            poster = fetch_poster(title)

            if poster:
                st.image(poster, use_container_width=True)
            else:
                st.write("Poster unavailable")

            st.markdown(f"**{title}**")
            st.progress(float(score))
            st.caption(f"Similarity: {score:.2%}")
