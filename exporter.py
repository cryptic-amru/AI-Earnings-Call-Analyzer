import json
import os


def save_json(data, filename):
    os.makedirs("outputs", exist_ok=True)

    path = os.path.join("outputs", filename)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"JSON saved to {path}")


def save_markdown(report, filename):
    os.makedirs("outputs", exist_ok=True)

    path = os.path.join("outputs", filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"Markdown report saved to {path}")