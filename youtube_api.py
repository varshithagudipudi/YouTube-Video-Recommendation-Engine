import os
import requests
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

BASE_URL = "https://www.googleapis.com/youtube/v3"

def search_videos(query, max_results=10):
    """Search YouTube videos by keyword."""
    url = f"{BASE_URL}/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": max_results,
        "key": API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data.get("items", [])

def get_video_details(video_ids):
    """Get detailed info for a list of video IDs."""
    url = f"{BASE_URL}/videos"
    params = {
        "part": "snippet,statistics",
        "id": ",".join(video_ids),
        "key": API_KEY
    }
    response = requests.get(url, params=params)
    return response.json().get("items", [])

if __name__ == "__main__":
    # Example: Search videos about Python
    results = search_videos("python programming", max_results=5)
    for video in results:
        video_id = video["id"]["videoId"]
        title = video["snippet"]["title"]
        print(f"{title} - https://youtu.be/{video_id}")
