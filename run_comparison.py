import json
import os
import re

from compare import compare_json_files, save_comparison


def quarter_key(quarter):
    """
    Converts:
    Q1 FY26 -> (26,1)
    Q2 FY26 -> (26,2)
    """

    match = re.search(r"Q([1-4])\s*FY(\d+)", quarter.upper())

    if not match:
        return (0, 0)

    q = int(match.group(1))
    fy = int(match.group(2))

    return (fy, q)


def main():

    output_folder = "outputs"

    json_files = [
        file
        for file in os.listdir(output_folder)
        if file.endswith(".json")
    ]

    if len(json_files) < 2:
        print("Need at least two JSON files.")
        return

    reports = []

    for file in json_files:

        path = os.path.join(output_folder, file)

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        reports.append(
            {
                "file": path,
                "company": data["company"],
                "quarter": data["quarter"]
            }
        )

    # Ensure all reports belong to the same company
    companies = {report["company"] for report in reports}

    if len(companies) != 1:
        print("Multiple companies found in outputs folder.")
        return

    reports.sort(key=lambda x: quarter_key(x["quarter"]))

    previous = reports[-2]
    current = reports[-1]

    print(f"\nPrevious Quarter : {previous['quarter']}")
    print(f"Current Quarter  : {current['quarter']}")

    report = compare_json_files(
        previous["file"],
        current["file"]
    )

    if report is None:
        print("Comparison failed.")
        return

    filename = (
        f"{previous['company'].replace(' ','_')}_"
        f"{previous['quarter'].replace(' ','')}_vs_"
        f"{current['quarter'].replace(' ','')}.md"
    )

    save_comparison(report, filename)

    print("\n✅ QoQ comparison completed successfully.")


if __name__ == "__main__":
    main()