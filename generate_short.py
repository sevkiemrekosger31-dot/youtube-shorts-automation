
import os
import json
import base64
import math
import re
import subprocess
from pathlib import Path

from anthropic import Anthropic
from openai import OpenAI

OUT = Path("output")
OUT.mkdir(exist_ok=True)

claude = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")
TEXT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
IMAGE_MODEL = os.getenv("IMAGE_MODEL", "gpt-image-1-mini")

IMAGE_COUNT = 8
MIN_SECONDS = 75
MAX_SECONDS = 90
FPS = 25


def run(command):
    subprocess.run(command, check=True)


def duration(path):
    result = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path)
    ])
    return float(result.decode().strip())


def ass_time(seconds):
    centiseconds = max(0, round(float(seconds) * 100))
    hours, remainder = divmod(centiseconds, 360000)
    minutes, remainder = divmod(remainder, 6000)
    seconds, cs = divmod(remainder, 100)
    return f"{hours}:{minutes:02}:{seconds:02}.{cs:02}"


def field(obj, key):
    if isinstance(obj, dict):
        return obj[key]
    return getattr(obj, key)


def clean_json(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    return json.loads(text)


def write_subtitles(segments):
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,95,95,350,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    with open(OUT / "subtitles.ass", "w", encoding="utf-8") as f:
        f.write(header)

        for seg in segments:
            start = float(field(seg, "start"))
            end = float(field(seg, "end"))
            words = str(field(seg, "text")).strip().split()

            if not words or end <= start:
                continue

            chunks = [
                words[i:i + 5]
                for i in range(0, len(words), 5)
            ]

            total = len(words)
            pos = start

            for chunk in chunks:
                nxt = pos + (end - start) * len(chunk) / total
                txt = " ".join(chunk)
                txt = txt.replace("\\", "")
                txt = txt.replace("{", "")
                txt = txt.replace("}", "")

                f.write(
                    f"Dialogue: 0,{ass_time(pos)},"
                    f"{ass_time(nxt)},Default,,0,0,0,,{txt}\n"
                )
                pos = nxt


print("1/7 - Claude hikaye yaziyor")

source = claude.messages.create(
    model=CLAUDE_MODEL,
    max_tokens=1500,
    messages=[{
        "role": "user",
        "content": (
            "Turkce, tamamen ozgun bir gizem ve gerilim "
            "YouTube Shorts hikayesi yaz. "
            "Yaklasik 230-250 kelime olsun. "
            "Ilk cumle cok merak uyandirsin. "
            "Gercekci karakterler ve mekanlar kullan. "
            "Olaylar giderek daha gizemli hale gelsin. "
            "Gereksiz tekrarlar yapma. "
            "Hikayenin sonunda izleyiciye iki secenek sun: "
            "A veya B. Yorum yapmaya tesvik et. "
            "Kanli veya asiri siddetli sahneler olmasin. "
            "Yalnizca seslendirilecek hikayeyi yaz."
        )
    }]
).content[0].text.strip()

print("2/7 - OpenAI hikayeyi duzenliyor")

result = client.responses.create(
    model=TEXT_MODEL,
    instructions=(
        "Sen profesyonel bir Turkce Shorts senaryo editorusun. "
        "Metni 230-250 kelimelik, dogal, sinematik ve "
        "surukleyici bir seslendirme metnine donustur. "
        "Kelime sayisini kontrol et. "
        "Kisa ama anlamli cumleler kur. "
        "Ilk 3 saniyede izleyiciyi yakala. "
        "Finalde A/B secimi olsun. "
        "Sadece seslendirilecek metni dondur."
    ),
    input=source
)

story = result.output_text.strip()
word_count = len(story.split())

print("Kelime sayisi:", word_count)

(OUT / "script.txt").write_text(
    story, encoding="utf-8"
)

print("3/7 - Turkce seslendirme olusturuluyor")

with client.audio.speech.with_streaming_response.create(
    model="tts-1",
    voice="onyx",
    input=story,
    speed=0.90
) as response:
    response.stream_to_file(OUT / "voice.mp3")

audio_len = duration(OUT / "voice.mp3")

print(f"Ses uzunlugu: {audio_len:.1f} saniye")

if not MIN_SECONDS <= audio_len <= MAX_SECONDS:
    raise ValueError(
        f"Ses {audio_len:.1f} saniye. "
        f"Hedef {MIN_SECONDS}-{MAX_SECONDS} saniye. "
        "Gorsel masrafina girilmeden durduruldu. "
        "Hikaye kelime sayisini veya ses hizini ayarlayin."
    )

print("4/7 - Altyazilar hazirlaniyor")

with open(OUT / "voice.mp3", "rb") as f:
    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=f,
        response_format="verbose_json",
        timestamp_granularities=["segment"]
    )

segments = field(transcription, "segments")

if not segments:
    raise RuntimeError("Altyazi zamanlari alinamadi")

write_subtitles(segments)

print("5/7 - Sinematik sahneler planlaniyor")

scene_result = client.responses.create(
    model=TEXT_MODEL,
    instructions=(
        "Return ONLY a valid JSON array of exactly "
        "8 English cinematic image prompts. "
        "Each prompt must depict a different sequential "
        "event from the provided Turkish story. "
        "Maintain consistent character appearance, "
        "clothing and locations across all scenes. "
        "Each prompt must be self-contained. "
        "Photorealistic cinematic film still, "
        "vertical 9:16 composition, dramatic lighting, "
        "realistic details, no text, no logos, "
        "no watermarks, no gore."
    ),
    input=story
)

prompts = clean_json(scene_result.output_text)

if (
    not isinstance(prompts, list)
    or len(prompts) != IMAGE_COUNT
    or not all(isinstance(p, str) for p in prompts)
):
    raise ValueError("8 gorsel komutu olusturulamadi")

(OUT / "scenes.json").write_text(
    json.dumps(prompts, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("6/7 - Yapay zeka gorselleri uretiliyor")

for i, prompt in enumerate(prompts, start=1):
    print(f"Gorsel {i}/{IMAGE_COUNT}")

    image_result = client.images.generate(
        model=IMAGE_MODEL,
        prompt=prompt,
        size="1024x1536",
        quality="medium",
        n=1
    )

    image_data = image_result.data[0].b64_json

    if not image_data:
        raise RuntimeError(
            f"Gorsel {i} icin veri alinamadi"
        )

    image_path = OUT / f"scene_{i:02d}.png"
    image_path.write_bytes(base64.b64decode(image_data))

print("7/7 - Shorts videosu hazirlaniyor")

scene_length = audio_len / IMAGE_COUNT
clips = []

for i in range(1, IMAGE_COUNT + 1):
    image_path = OUT / f"scene_{i:02d}.png"
    clip_path = OUT / f"clip_{i:02d}.mp4"

    clips.append(clip_path)

    frames = math.ceil(scene_length * FPS)

    video_filter = (
        "scale=1200:2134:"
        "force_original_aspect_ratio=increase,"
        "crop=1200:2134,"
        "zoompan="
        "z='min(zoom+0.0003,1.15)':"
        "d=1:"
        "x='iw/2-(iw/zoom/2)':"
        "y='ih/2-(ih/zoom/2)':"
        "s=1080x1920:"
        f"fps={FPS},"
        f"trim=duration={scene_length:.4f},"
        "setpts=PTS-STARTPTS"
    )

    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-y",
        "-loop", "1",
        "-framerate", str(FPS),
        "-i", str(image_path),
        "-vf", video_filter,
        "-frames:v", str(frames),
        "-an",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "24",
        "-pix_fmt", "yuv420p",
        str(clip_path)
    ])

with open(OUT / "clips.txt", "w") as f:
    for clip in clips:
        f.write(f"file '{clip.name}'\n")

run([
    "ffmpeg", "-hide_banner", "-loglevel", "error",
    "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", str(OUT / "clips.txt"),
    "-c", "copy",
    str(OUT / "joined.mp4")
])

run([
    "ffmpeg", "-hide_banner", "-loglevel", "error",
    "-y",
    "-i", str(OUT / "joined.mp4"),
    "-i", str(OUT / "voice.mp3"),
    "-vf", "ass=output/subtitles.ass",
    "-map", "0:v:0",
    "-map", "1:a:0",
    "-c:v", "libx264",
    "-preset", "veryfast",
    "-crf", "24",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-b:a", "160k",
    "-t", str(audio_len),
    "-movflags", "+faststart",
    str(OUT / "short.mp4")
])

print("VIDEO HAZIR: output/short.mp4")
print(f"Sure: {audio_len:.1f} saniye")
print("Cozunurluk: 1080x1920")
print("Gorsel sayisi:", IMAGE_COUNT)
