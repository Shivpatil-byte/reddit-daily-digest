import streamlit as st
from scraper import get_top_posts
from summarizer import summarize_post

st.set_page_config(page_title="Reddit Daily Digest", layout="wide")
st.title("📰 Reddit Daily Digest Bot")

subreddits = ["technology", "Cricket", "india"]

if st.button("Fetch Today's Top Posts 🚀"):
    for sub in subreddits:
        st.subheader(f"r/{sub}")
        posts = get_top_posts(sub)

        for post in posts:
            summary = summarize_post(post["title"], post["text"])

            st.markdown(f"### {post['title']}")
            st.write(f"📝 {summary}")
            st.write(f"⬆️ {post['upvotes']} upvotes")
            st.markdown(f"[Read More]({post['url']})")
            st.divider()
