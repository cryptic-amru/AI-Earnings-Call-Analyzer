import os
import re


def extract_metadata(file_path):
    """
    Extract company name and quarter from the PDF filename.
    """

    filename = os.path.basename(file_path)
    filename = os.path.splitext(filename)[0]

    # Quarter
    quarter_match = re.search(r"(Q[1-4]\s*FY\d{2})", filename, re.IGNORECASE)

    if quarter_match:
        quarter = quarter_match.group(1).upper().replace(" ", "")
        quarter = quarter.replace("FY", " FY")
    else:
        quarter = "Not Mentioned"

    # Company
    company = re.sub(r"Q[1-4]\s*FY\d{2}", "", filename, flags=re.IGNORECASE)

    company = company.replace("_", " ")
    company = company.replace("-", " ")
    company = company.strip()

    return company, quarter