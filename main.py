
import pickle
import streamlit as st

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []

    for i in distances[1:6]:
        recommended_movie_names.append(
            movies.iloc[i[0]].title
        )

    return recommended_movie_names


st.header('Movie Recommender System')

movies = pickle.load(open('movies.pkl', 'rb'))
import gzip

with gzip.open('similarity.pkl.gz', 'rb') as f:
    similarity = pickle.load(f)

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):

    recommended_movie_names = recommend(selected_movie)

    st.subheader("Recommended Movies For You:")

    for i, movie in enumerate(recommended_movie_names, 1):
        st.write(f"**{i}. {movie}**")
