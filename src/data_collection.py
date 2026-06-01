import os
from urllib import response
import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load hidden environment variables from .env file
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    raise ValueError("API Key not found. Please set YOUTUBE_API_KEY in your .env file.")

# Initialize the YouTube API Client
youtube = build("youtube", "v3", developerKey=API_KEY)

def fetch_channel_uploads_id(channel_id: str) -> str:
    """Fetches the internal 'Uploads' playlist ID for a given channel."""
    try:
        response = youtube.channels().list(
            part="contentDetails", 
            id=channel_id
        ).execute()
        print(response)
        
        if not response.get("items"):
            raise ValueError(f"Channel ID {channel_id} not found.")
            
        return response["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    except Exception as e:
        print(f"Error fetching channel details: {e}")
        return None

def extract_video_metadata(playlist_id: str, max_results: int) -> pd.DataFrame:
    """Paginates through a channel's uploads playlist and compiles core metadata."""
    video_data = []
    next_page_token = None

    print(f"Starting data ingestion for playlist: {playlist_id}")
    
    while len(video_data) < max_results:
        playlist_response = youtube.playlistItems().list(
            part="snippet",
            playlistId=playlist_id,
            maxResults=min(50, max_results - len(video_data)),
            pageToken=next_page_token
        ).execute()

        batch_ids = []
        batch_snippets = {}

        for item in playlist_response.get("items", []):
            video_id = item["snippet"]["resourceId"]["videoId"]
            title = item["snippet"]["title"]
            thumbnails = item["snippet"]["thumbnails"]
            
            # Grabs highest resolution available
            thumb_url = (
                thumbnails.get("maxres", {}).get("url") or 
                thumbnails.get("high", {}).get("url") or 
                thumbnails.get("default", {}).get("url")
            )

            batch_ids.append(video_id)
            batch_snippets[video_id] = {"title": title, "thumbnail_url": thumb_url}

        # The Playlist API doesn't yield view metrics, we must query the videos endpoint
        if batch_ids:
            stats_response = youtube.videos().list(
                part="statistics", 
                id=",".join(batch_ids)
            ).execute()

            for item in stats_response.get("items", []):
                v_id = item["id"]
                views = int(item["statistics"].get("viewCount", 0))

                video_data.append({
                    "video_id": v_id,
                    "title": batch_snippets[v_id]["title"],
                    "thumbnail_url": batch_snippets[v_id]["thumbnail_url"],
                    "views": views
                })

        next_page_token = playlist_response.get("nextPageToken")
        if not next_page_token:
            break

    return pd.DataFrame(video_data)

if __name__ == "__main__":
    # Example target: Marques Brownlee (MKBHD) channel ID
    TARGET_CHANNEL_ID = "UCBJycsmduvYEL83R_U4JriQ" 
    MAX_VIDEOS = 250
    
    uploads_id = fetch_channel_uploads_id(TARGET_CHANNEL_ID)
    
    if uploads_id:
        df_raw = extract_video_metadata(uploads_id, max_results=MAX_VIDEOS)
        
        # Ensure target directory exists and save metrics securely
        os.makedirs("data", exist_ok=True)
        output_path = "data/youtube_raw_data.csv"
        df_raw.to_csv(output_path, index=False)
        
        print("\n--- Data Ingestion Successful ---")
        print(f"Saved {len(df_raw)} unique rows to '{output_path}'")
        print(df_raw.head())