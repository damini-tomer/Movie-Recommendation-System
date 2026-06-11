import streamlit as st
import requests
import pandas as pd
# def fetch_poster(movie_id):
#     response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US'.format(movie_id))
#     data = response.json()
#     return  "https://image.tmdb.org/t/p/w500/{poster_path}"
# def fetch_poster(movie_id):
#     url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
#     data = requests.get(url)
#     data = data.json()
#     poster_path = data['poster_path']
#     full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
#     return full_path
def recommend(movie):
        movie_index = movies[movies['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity[movie_index])),reverse=True,key=lambda x:x[1])
        #movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
        recommended_movies = []
        recommended_movies_pos=[]
        for i in distances:
            movie_id=movies.iloc[i[0]].movie_id
            #movie_id=i[0]
            recommended_movies.append(movies.iloc[i[0]].title)
            # recommended_movies_pos.append(fetch_poster(movie_id))

        return recommended_movies
st.title('Movie Recommendation')
import pickle
movies_dict=pickle.load(open('movies_dict.pkl', 'rb'))
movies=pd.DataFrame(movies_dict)
similarity=pickle.load(open('similarity.pkl', 'rb'))
select_movie = st.selectbox('would you like?',
                      movies['title'].values)
if st.button('Recommend'):
    names=recommend(select_movie)
    st.write(f"1. {names[0]}")
    st.write(f"2. {names[1]}")
    st.write(f"3. {names[2]}")
    st.write(f"4. {names[3]}")
    st.write(f"5. {names[4]}")
    # col1,col2,col3,col4,col5=st.columns(5)
    # with col1:
    #     st.header(names[0])
        # st.image(posters[0])
    # with col2:
    #     st.header(names[1])
        # st.image(posters[1])
    # with col3:
    #         st.header(names[2])
            # st.image(posters[2])
    # with col4:
    #     st.header(names[3])
        # st.image(posters[3])
    # with col5:
    #     st.header(names[4])
        # st.image(posters[4])