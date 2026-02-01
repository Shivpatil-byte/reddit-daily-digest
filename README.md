#  Reddit Daily Digest Bot

A simple Streamlit app that fetches today's top posts from selected subreddits and displays short summaries along with upvotes and direct links.

---

##  Features
- Fetches top posts from:
  - r/technology
  - r/Cricket
  - r/india
- Shows:
  - Post title
  - One-line summary
  - Upvotes
  - Link to original post
- Clean and interactive Streamlit UI
- No Reddit API or authentication required

---

##  System Architecture

This project follows a **multi-agent pipeline**:

1. **Scraper Agent (`scraper.py`)**
   - Fetches top Reddit posts using Reddit’s public JSON API.

2. **Summarizer Agent (`summarizer.py`)**
   - Generates a short one-line summary for each post using lightweight local NLP heuristics.

3. **Display Agent (`app.py`)**
   - Renders the results in a Streamlit web interface.

---

##  Tech Stack
- Python
- Streamlit
- Requests

---

##  Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Shivpatil-byte/reddit-daily-digest.git
cd reddit-daily-digest


## Step 2:  python -m venv venv
##          venv\Scripts\activate   # Windows
## Step 3:  pip install -r requirements.txt
## Step 4:  python -m streamlit run app.py

## Sample Output:
## The app displays today’s top Reddit posts with summaries, upvotes, and direct links in a clean UI.

