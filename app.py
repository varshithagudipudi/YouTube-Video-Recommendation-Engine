from flask import Flask, render_template, request
from recommender import YouTubeRecommender

app = Flask(__name__)
recommender = YouTubeRecommender()

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    search_query = ""

    if request.method == "POST":
        search_query = request.form.get("query")
        if search_query:
            recommendations = recommender.recommend_by_title(search_query, top_n=5)
            recommendations = [] if recommendations is None or recommendations.empty else recommendations.to_dict(orient="records")

    return render_template("index.html", recommendations=recommendations, search_query=search_query)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
