import csv
import time
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi

base = Path(__file__).resolve().parent / "knowledge_base"
raw_folder = base / "raw"
raw_folder.mkdir(exist_ok=True)

api = YouTubeTranscriptApi()

with open(base / "sources.csv", encoding="utf-8") as file:
    sources = list(csv.DictReader(file))

for source in sources:
    source_id = source["id"]
    topic = source["topic"]

    print(f"\n{source_id}: {topic}")

    if source["platform"] != "YouTube":
        print("Manual collection required")
        continue

    destination = raw_folder / f"{source_id}.txt"

    if destination.exists() and destination.stat().st_size > 0:
        print("Already collected")
        continue

    video_id = parse_qs(
        urlparse(source["url"]).query
    )["v"][0]

    try:
        transcript = api.fetch(video_id, languages=["en"])

        lines = [
            f"Topic: {topic}",
            f"Source: {source['url']}",
            f"Auto-generated: {transcript.is_generated}",
            ""
        ]

        for snippet in transcript:
            lines.append(
                f"[{snippet.start:.1f}s] {snippet.text}"
            )

        destination.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

        print(f"Saved: {destination.name}")

        time.sleep(3)

    except Exception as error:
        print(f"Failed: {type(error).__name__}")

        if (
            type(error).__name__ in ["RequestBlocked", "IpBlocked"]
            or "429" in str(error)
        ):
            print("Requests blocked. Stopping collection.")
            break

youtube_sources = [
    s for s in sources if s["platform"] == "YouTube"
]

collected = [
    s for s in youtube_sources
    if (raw_folder / f"{s['id']}.txt").exists()
]

print("\nCOLLECTION SUMMARY")
print(f"YouTube transcripts collected: {len(collected)}/25")
print("Coursera: Manual collection required")
