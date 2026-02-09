import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_title):
    response = requests.get(f"http://www.omdbapi.com/?t={movie_title}&apikey=6a9313aa")
    data = response.json()
    return data['Poster']

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommend_movies_posters = []
    for i in movies_list:
        movie_title = movies.iloc[i[0]].title
        # fetch poster from OMDB API
        recommended_movies.append(movie_title)
        recommend_movies_posters.append(fetch_poster(movie_title))
    return recommended_movies, recommend_movies_posters

st.title('Movie Recommender System')

movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl','rb'))

selected_movie_name = st.selectbox(
    'Select the Movie',
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])
