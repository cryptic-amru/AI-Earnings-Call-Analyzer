import json
import os
import time

from dotenv import load_dotenv
from google import genai

from prompts import COMPARISON_PROMPT

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MAX_RETRIES = 3
RETRY_WAIT = 45


def clean_markdown(text):

    text = text.strip()

    if text.startswith("```markdown"):
        text = text.replace("```markdown", "", 1)

    if text.startswith("```md"):
        text = text.replace("```md", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def compare_json_files(previous_file, current_file):

    with open(previous_file, "r", encoding="utf-8") as f:
        previous_data = json.load(f)

    with open(current_file, "r", encoding="utf-8") as f:
        current_data = json.load(f)

    return compare_quarters(previous_data, current_data)


def compare_quarters(previous_data, current_data):

    previous_json = json.dumps(previous_data, indent=2)

    current_json = json.dumps(current_data, indent=2)

    prompt = f"""
{COMPARISON_PROMPT}

Previous Quarter

{previous_json}

Current Quarter

{current_json}
"""

    for attempt in range(MAX_RETRIES):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return clean_markdown(response.text)

        except Exception as e:

            error = str(e)

            if "429" in error:

                print(f"Rate limit reached. Waiting {RETRY_WAIT} seconds...")

                time.sleep(RETRY_WAIT)

                continue

            print(e)

            return None

    return None


def save_comparison(report, filename):

    os.makedirs("outputs", exist_ok=True)

    path = os.path.join("outputs", filename)

    with open(path, "w", encoding="utf-8") as f:

        f.write(report)

    print(f"Comparison saved to {path}")