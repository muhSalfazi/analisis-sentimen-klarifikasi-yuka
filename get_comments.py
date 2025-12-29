import os
import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load env
load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
VIDEO_ID = os.getenv("YOUTUBE_VIDEO_ID")
MAX_RESULTS = int(os.getenv("MAX_RESULTS", 200))

# get API key
if not YOUTUBE_API_KEY:
    raise ValueError("YOUTUBE_API_KEY tidak ditemukan di file .env")

# Build YouTube API client
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY,
                cache_discovery=False)


def get_video_comments(video_id, max_results=100):
    comments = []
    next_page_token = None

    while len(comments) < max_results:
        try:
            request = youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=min(100, max_results - len(comments)),
                pageToken=next_page_token,
                textFormat="plainText"
            )
            response = request.execute()

            for item in response["items"]:
                comment = item["snippet"]["topLevelComment"]["snippet"]
                comments.append({
                    "author": comment["authorDisplayName"],
                    "comment": comment["textDisplay"],
                    "likes": comment["likeCount"],
                    "published_at": comment["publishedAt"]
                })

            next_page_token = response.get("nextPageToken")

            if not next_page_token:
                break

        except Exception as e:
            print(f"Error: {e}")
            break

    return comments


print(f"ngambil komentar dari video ID: {VIDEO_ID}")
comments_data = get_video_comments(VIDEO_ID, MAX_RESULTS)

# Save to CSV
df = pd.DataFrame(comments_data)
df.to_csv("comments.csv", index=False)

print(f"Berhasil mengambil {len(comments_data)} komentar")
print(f"Data disimpan ke comments.csv")
