import time
import requests
from bs4 import BeautifulSoup
from pathlib import Path

base_url = (
    "https://academy.claude.com/courses/"
    "ai-capabilities-and-limitations/"
)

lessons = [
    "intro-to-ai-capabilities-and-limitations",
    "what-we-mean-by-ai",
    "how-ai-gets-its-character",
    "next-token-prediction",
    "try-it-out",
    "knowledge",
    "try-it-out-31vzkl2dgi907",
    "working-memory",
    "try-it-out-q7hdjm9twcbt",
    "steerability",
    "try-it-out-y02xgkpa6wa7",
    "when-properties-collide",
    "next-steps"
]

folder = Path("knowledge_base/raw/anthropic")
folder.mkdir(parents=True, exist_ok=True)

for number, lesson in enumerate(lessons, start=1):
    url = base_url + lesson

    print(f"\nLesson {number}: {lesson}")

    try:
        response = requests.get(url, timeout=30)

        if response.status_code in (403, 429):
            print("Access restricted. Stopping collection.")
            break

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        main = soup.find("main") or soup.body

        if not main:
            print("No lesson content found")
            continue

        content = main.get_text(separator="\n", strip=True)

        destination = folder / f"lesson_{number:02d}.txt"

        destination.write_text(
            f"Source: {url}\n\n{content}",
            encoding="utf-8"
        )

        print(f"Saved: {destination.name}")
        print(f"Words: {len(content.split())}")

        time.sleep(2)

    except requests.RequestException as error:
        print(f"Failed: {type(error).__name__}")

print("\nCOLLECTION COMPLETE")
print(f"Lesson files saved: {len(list(folder.glob('lesson_*.txt')))}/13")
