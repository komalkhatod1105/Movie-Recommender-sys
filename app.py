import pickle
import requests
import streamlit as st

# ------------------ PAGE CONFIG ------------------

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ------------------ CSS ------------------

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#141E30,#243B55);
color:white;
}

.main-title{
text-align:center;
font-size:55px;
font-weight:bold;
color:#ff4b4b;
animation:glow 2s infinite alternate;
margin-bottom:20px;
}

@keyframes glow{

from{
text-shadow:0 0 10px red;
}

to{
text-shadow:0 0 30px orange;
}

}

.movie-card{

background:#1c1c1c;
padding:12px;
border-radius:15px;
box-shadow:0px 0px 15px rgba(255,255,255,.15);
transition:.4s;

}

.movie-card:hover{

transform:translateY(-10px);
box-shadow:0px 0px 25px crimson;

}

.poster{

border-radius:15px;

}

.movie-name{

text-align:center;
font-size:18px;
font-weight:bold;
padding-top:10px;
color:white;

}

.fade{

animation:fadeIn 1s;

}

@keyframes fadeIn{

0%{
opacity:0;
transform:translateY(30px);
}

100%{
opacity:1;
transform:translateY(0px);
}

}

div.stButton>button{

width:100%;
height:60px;
font-size:22px;
font-weight:bold;
border-radius:40px;
background:#ff4b4b;
color:white;
border:none;
transition:.4s;

}

div.stButton>button:hover{

background:#ff0000;
transform:scale(1.05);

}

</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------

st.markdown("""
<div class='main-title'>
🎬 Movie Recommender System
</div>
""", unsafe_allow_html=True)

st.write("### 🍿 Discover movies similar to your favourite one!")

# ------------------ LOAD FILES ------------------

movies = pickle.load(open("movie/movie_list.pkl", "rb"))
similarity = pickle.load(open("model/similarity.pkl", "rb"))

movie_list = movies["title"].values

# ------------------ POSTER FUNCTION ------------------

API_KEY = "df23971748f328d688c74bd64423ba03"

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

    data = requests.get(url)

    if data.status_code != 200:
        return "https://via.placeholder.com/300x450?text=No+Image"

    data = data.json()

    poster_path = data.get("poster_path")

    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path

    return "https://via.placeholder.com/300x450?text=No+Image"

# ------------------ RECOMMEND FUNCTION ------------------

def recommend(movie):

    index = movies[movies["title"] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movie_names.append(
            movies.iloc[i[0]].title
        )

        recommended_movie_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movie_names, recommended_movie_posters

# ------------------ SELECT BOX ------------------

selected_movie = st.selectbox(
    "🎥 Select Movie",
    movie_list
)

# ------------------ BUTTON ------------------

if st.button("🔥 Recommend Movies"):

    names, posters = recommend(selected_movie)

    st.write("")
    st.subheader("Recommended Movies")

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            st.markdown("<div class='fade'>", unsafe_allow_html=True)

            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)

            st.image(
                posters[i],
                use_container_width=True
            )

            st.markdown(
                f"<div class='movie-name'>{names[i]}</div>",
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown(
"<center>Made by Komal Khatod</center>",
unsafe_allow_html=True
)