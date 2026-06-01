from googleapiclient.discovery import build
import os
from dotenv import load_dotenv

load_dotenv()

youtube = build(
    "youtube",
    "v3",
    developerKey=os.getenv("YOUTUBE_API_KEY")
)

response = youtube.channels().list(
    part="snippet",
    id="UCBJycsmduvYELg8RUMBgvRRA"
).execute()

print(response)