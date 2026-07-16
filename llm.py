import os
import time

from dotenv import load_dotenv
from google import genai
from prompts import SYSTEM_PROMPT, FINAL_SUMMARY_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MAX_RETRIES = 3
RETRY_WAIT = 45


def clean_json(text):
    """
    Removes Markdown code fences from Gemini output.
    """

    text = text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def generate_with_retry(prompt, task_name):
    """
    Sends a prompt to Gemini with retry logic.
    """

    for attempt in range(MAX_RETRIES):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return clean_json(response.text)

        except Exception as e:

            error = str(e)

            # Daily quota exhausted
            if "GenerateRequestsPerDayPerProjectPerModel-FreeTier" in error:

                print("\n❌ Gemini free-tier quota reached.")
                print("Please wait for quota reset or use another project.")
                return None

            # Temporary rate limit
            if "429" in error or "RESOURCE_EXHAUSTED" in error:

                print(
                    f"\n⚠ Rate limit reached."
                    f"\nRetrying in {RETRY_WAIT} seconds..."
                    f"\nAttempt {attempt + 1}/{MAX_RETRIES}"
                )

                time.sleep(RETRY_WAIT)
                continue

            print(f"\n❌ Error while {task_name}:")
            print(e)

            return None

    print(f"\n❌ Failed while {task_name}.")
    return None


def summarize_chunk(text):
    """
    Summarizes one transcript chunk.
    """

    prompt = f"""
{SYSTEM_PROMPT}

Transcript:

{text}
"""

    return generate_with_retry(prompt, "summarizing transcript")


def merge_summaries(summary_text):
    """
    Merges chunk summaries into one report.
    """

    prompt = f"""
{FINAL_SUMMARY_PROMPT}

Chunk Summaries:

{summary_text}
"""

    return generate_with_retry(prompt, "merging summaries")