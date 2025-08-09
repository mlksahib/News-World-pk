from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Dummy data for demonstration
ARTICLES = [
    {"title": "BBC Urdu Headline", "url": "https://www.bbc.com/urdu", "category": "General", "language": "ur", "source": "BBC Urdu"},
    {"title": "BBC English Headline", "url": "https://www.bbc.com/news", "category": "World", "language": "en", "source": "BBC News"}
]

@app.route("/")
def home():
    language_filter = request.args.get("language")
    category_filter = request.args.get("category")
    source_filter = request.args.get("source")

    filtered_articles = ARTICLES
    if language_filter:
        filtered_articles = [a for a in filtered_articles if a["language"] == language_filter]
    if category_filter:
        filtered_articles = [a for a in filtered_articles if a["category"] == category_filter]
    if source_filter:
        filtered_articles = [a for a in filtered_articles if a["source"] == source_filter]

    sources = sorted(set(a["source"] for a in ARTICLES))
    categories = sorted(set(a["category"] for a in ARTICLES))
    return render_template("index.html", articles=filtered_articles, sources=sources, categories=categories)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
