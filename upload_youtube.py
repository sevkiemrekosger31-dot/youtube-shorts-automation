
import os
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

VIDEO_PATH = Path("output/short.mp4")

if not VIDEO_PATH.exists():
    raise FileNotFoundError(f"Video bulunamadı: {VIDEO_PATH}")

credentials = Credentials(
    token=None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YOUTUBE_CLIENT_ID"],
    client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/youtube.upload"],
)

credentials.refresh(Request())

youtube = build("youtube", "v3", credentials=credentials)

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": "A Mysterious Choice... | Part 1 #Shorts",
            "description": (
                "What would you choose? A or B?\n"
                "Comment your decision below!\n"
                "#Shorts #Mystery #InteractiveStory"
            ),
            "categoryId": "24",
        },
        "status": {
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False,
        },
    },
    media_body=MediaFileUpload(
        str(VIDEO_PATH),
        mimetype="video/mp4",
        resumable=True,
        chunksize=5 * 1024 * 1024,
    ),
)

response = None
while response is None:
    status, response = request.next_chunk()
    if status:
        print(f"Yükleme: %{status.progress() * 100:.0f}")

print("Video başarıyla yüklendi!")
print("Video ID:", response["id"])
