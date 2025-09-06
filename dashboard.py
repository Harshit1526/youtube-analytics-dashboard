import streamlit as st
import sqlite3
import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

DB_NAME = "youtube_trending.db"

def load_data():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("SELECT * FROM trending_videos", conn)
    conn.close()
    return df

st.set_page_config(page_title="YouTube Trending Dashboard", layout="wide")
st.title("📊 YouTube Trending Videos")

df = load_data()

if df.empty:
    st.warning("No data found. Please run `main.py` first.")
else:
    # Sidebar filters
    st.sidebar.header("Filters")
    channels = st.sidebar.multiselect("Filter by Channel", df["channel"].unique())
    search_keyword = st.sidebar.text_input("Search in title:")

    filtered_df = df.copy()

    if channels:
        filtered_df = filtered_df[filtered_df["channel"].isin(channels)]
    if search_keyword:
        filtered_df = filtered_df[filtered_df["title"].str.contains(search_keyword, case=False, na=False)]

    st.dataframe(filtered_df, use_container_width=True)

    # WordCloud for video titles
    st.subheader("Word Cloud of Video Titles")
    text = " ".join(title for title in filtered_df["title"])
    if text.strip():
        wc = WordCloud(width=800, height=400, background_color="white").generate(text)
        fig, ax = plt.subplots()
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.info("No titles to generate word cloud.")
