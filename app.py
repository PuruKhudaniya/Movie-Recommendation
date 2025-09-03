# Streamlit app for Movie Recommendation
import streamlit as st
import joblib

st.title('Movie Recommendation — Advanced Demo')

try:
    item_sim = joblib.load('src/item_sim_df.joblib')
    genre_sim = joblib.load('src/genre_sim_df.joblib')
    movies = joblib.load('src/movies_df.joblib')
    ratings = joblib.load('src/ratings_df.joblib')
except Exception as e:
    st.error('Model artifacts not found. Run train.py to create necessary files.\n' + str(e))
    st.stop()

st.subheader('Recommend for existing user')
user_id = st.number_input('User id (1-8)', min_value=1, max_value=100, value=1, step=1)
if st.button('Recommend for user'):
    user_ratings = ratings[ratings['userId']==user_id]
    if user_ratings.empty:
        st.info('No ratings found for this user. Showing top popular movies.')
        st.table(movies.head(5)[['title','genres']])
    else:
        scores = {}
        for _, row in user_ratings.iterrows():
            movie = int(row['movieId'])
            rating = row['rating']
            sim_scores = item_sim.loc[movie]
            for m, s in sim_scores.items():
                scores[m] = scores.get(m, 0) + s * (rating/5.0)
        for m in user_ratings['movieId']:
            scores.pop(int(m), None)
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:5]
        recs = [movies[movies['movieId']==m].iloc[0]['title'] for m,_ in ranked]
        st.write('Recommendations:')
        for r in recs:
            st.write('-', r)

st.subheader('Recommend by movie title (content-based)')
movie_title = st.text_input('Movie title', 'Inception')
if st.button('Recommend similar movies'):
    try:
        mid = int(movies[movies['title'].str.lower()==movie_title.lower()]['movieId'].values[0])
        sims = genre_sim.loc[mid].drop(index=mid)
        top = sims.sort_values(ascending=False).head(5)
        recs = [movies[movies['movieId']==i].iloc[0]['title'] for i in top.index]
        st.write('Similar to', movie_title)
        for r in recs:
            st.write('-', r)
    except Exception as e:
        st.error('Movie not found. Try exact title.')
