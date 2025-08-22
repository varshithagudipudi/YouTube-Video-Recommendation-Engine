import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class YouTubeRecommender:
    def __init__(self, csv_path="data/videos.csv"):
        # Load dataset
        self.df = pd.read_csv(csv_path)
        
        # Fill empty values
        self.df.fillna("", inplace=True)
        
        # Combine title + description into one text field
        self.df["text"] = self.df["title"] + " " + self.df["description"]
        
        # Create TF-IDF matrix
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["text"])
        
        # Compute similarity matrix
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

    def recommend_by_index(self, index, top_n=5):
        """Recommend videos similar to the video at the given index."""
        scores = list(enumerate(self.similarity_matrix[index]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        top_indices = [i for i, _ in scores[1:top_n+1]]
        return self.df.iloc[top_indices]

    def recommend_by_title(self, query, top_n=5):
        """Find video by keyword (in title OR description) and recommend similar ones."""
        # Search in title + description
        match = self.df[self.df["text"].str.contains(query, case=False, na=False)]
        
        if match.empty:
            print(f"No match found for '{query}'.")
            return pd.DataFrame()
        
        # Take the first best match
        index = match.index[0]
        return self.recommend_by_index(index, top_n=top_n)


if __name__ == "__main__":
    recommender = YouTubeRecommender()
    # Example: Recommend based on a keyword in title or description
    recommendations = recommender.recommend_by_title("python", top_n=5)
    if not recommendations.empty:
        print(recommendations[["title", "view_count", "like_count"]])