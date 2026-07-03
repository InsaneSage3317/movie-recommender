import streamlit as st
import pickle
import pandas as pd
import urllib.request
import os

movies = pickle.load(open('movies.pkl', 'rb'))
similarity_filename = 'similarity.pkl'
if not os.path.exists(similarity_filename):
    with st.spinner("Fetching data, please wait...."):
        HF_URL = "https://huggingface.co/datasets/abhilesh-3/movie-similarity-matrix/resolve/main/similarity.pkl?download=true"
        urllib.request.urlretrieve(HF_URL, similarity_filename)
similarity = pickle.load(open(similarity_filename, 'rb'))

def recommend(movie):
  movie_index = movies[movies['title'] == movie].index[0]
  distances = similarity[movie_index]
  movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

  recommended_movies = []
  for i in movies_list:
    
    recommended_movies.append(movies.iloc[i[0]].title)
  return recommended_movies 

st.title('Movie recommender system')

selected_movie = st.selectbox(
    "Type or select a movie:",
    movies['title'].values
)

if st.button('Recoommend', type="primary"):
    with st.spinner("Finding matches...."):
        recommendations = recommend(selected_movie)
        st.write(selected_movie)
    st.success("Here are your top recommendations:")    
    cols = st.columns(5)
    for index, col in enumerate(cols):
        with col:
            st.markdown(f"**{recommendations[index]}**")