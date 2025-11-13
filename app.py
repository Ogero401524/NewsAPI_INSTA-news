from flask import Flask, render_template, request
import requests
from config import API_KEYNEWS

app = Flask(__name__)
@app.route("/")
def index():
    query = request.args.get('query','lastest')
    url = f"https://newsapi.org/v2/everything?q={query}&apiKey={API_KEYNEWS}"
    response = requests.get(url)
    newsData = response.json()
    articles = newsData.get('articles', [])

    # Filter out Yahoo articles and articles with "removed" in the title

    return render_template('index.html', articles=articles, query=query)



if __name__ == "__main__":
    app.run(debug=True)