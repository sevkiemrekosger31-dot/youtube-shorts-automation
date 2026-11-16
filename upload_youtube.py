
import os
import json
import re
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

VIDEO_PATH = Path("output/short.mp4")
SCRIPT_PATH = Path("output/script.txt")
METADATA_PATH = Path("output/youtube_metadata.json")

if not VIDEO_PATH.exists():
    raise FileNotFoundError(f"Video bulunamadi: {VIDEO_PATH}")


def create_metadata():
    if METADATA_PATH.exists():
        try:
            data = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
            if data.get("title") and data.get("description"):
                return data
        except (ValueError, OSError):
            pass

    fallback = {
        "title": "BU HIKAYENIN SONUNU SEN BELIRLE! 😱 #Shorts",
        "description": (
            "Gizemli bir olay, iki zor secenek!\n\n"
            "Sen olsaydin A mi B mi secerdin?\n"
            "Kararini yorumlara yaz!\n"
            "Devam bolumunu kacirmamak icin abone ol.\n\n"
            "#Shorts #GizemliHikayeler #InteraktifHikaye"
        )
    }

    if not SCRIPT_PATH.exists():
        print("Hikaye dosyasi bulunamadi. Varsayilan baslik kullaniliyor.")
        return fallback

    story = SCRIPT_PATH.read_text(encoding="utf-8").strip()

    if not story:
        return fallback

    from openai import OpenAI

    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    prompt = f"""
Sen profesyonel bir Turkce YouTube Shorts editorusun.

Asagidaki hikayeye ozel, cok merak uyandirici bir
YouTube basligi ve aciklamasi hazirla.

KURALLAR:
- Baslik tamamen Turkce olmali.
- Baslik 40-65 karakter civarinda olmali.
- Baslik hikayedeki gercek olaya dayanmalı.
- Baslik hikayenin sonunu aciklamamali.
- En fazla 1 emoji kullan.
- Tiklama meraki uyandirsin ama yaniltici olmasin.
- Hikayede bolum numarasi varsa onu koru.
- Bolum numarasi yoksa "Bölüm 1" ekle.
- Aciklama tamamen Turkce olmali.
- Aciklama hikayeye ozel 2 merak uyandirici cumle icermeli.
- Izleyiciye A mi B mi sececegini sor.
- Yorum yapmaya ve abone olmaya davet et.
- #Shorts #GizemliHikayeler etiketlerini ekle.
- Yalnizca gecerli JSON dondur.

JSON FORMATI:
{{
  "title": "Baslik",
  "description": "Aciklama"
}}

HIKAYE:
{story[:10000]}
"""

    try:
        result = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt
        )

        raw = result.output_text.strip()
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)

        data = json.loads(raw)

        title = str(data["title"]).strip()
        description = str(data["description"]).strip()

        if not title or not description:
            return fallback

        if len(title) > 100:
            title = title[:97].rstrip() + "..."

        metadata = {
            "title": title,
            "description": description[:4900]
        }

        METADATA_PATH.write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        return metadata

    except Exception as error:
        print(f"Baslik olusturma hatasi: {error}")
        return fallback


metadata = create_metadata()

print("YouTube basligi:", metadata["title"])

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
            "title": metadata["title"],
            "description": metadata["description"],
            "categoryId": "24",
            "defaultLanguage": "tr",
            "defaultAudioLanguage": "tr"
        },
        "status": {
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False
        }
    },
    media_body=MediaFileUpload(
        str(VIDEO_PATH),
        mimetype="video/mp4",
        resumable=True,
        chunksize=5 * 1024 * 1024
    )
)

response = None

while response is None:
    status, response = request.next_chunk()

    if status:
        print(f"Yukleme: %{status.progress() * 100:.0f}")

print("Video basariyla yuklendi!")
print("Video ID:", response["id"])
print("Baslik:", metadata["title"])
