def analyze(data):
    """
    Performs basic analysis on the parsed earnings data.
    """

    analysis = {}

    analysis["company"] = data.get("company", "Unknown")
    analysis["quarter"] = data.get("quarter", "Unknown")

    analysis["sentiment"] = data.get(
        "management_sentiment",
        "Not Mentioned"
    )

    analysis["takeaway"] = data.get(
        "investment_takeaway",
        "Not Mentioned"
    )

    analysis["bull_case"] = data.get(
        "bull_case",
        []
    )

    analysis["bear_case"] = data.get(
        "bear_case",
        []
    )

    analysis["guidance"] = data.get(
        "guidance",
        "Not Mentioned"
    )
    analysis["growth_drivers"] = data.get("growth_drivers", [])

    analysis["headwinds"] = data.get("headwinds", [])

    analysis["capital_allocation"] = data.get("capital_allocation", "Not Mentioned")

    analysis["confidence"] = data.get("confidence", "Unknown")

    analysis["financial_highlights"] = data.get(
        "financial_highlights",
        {}
    )

    return analysis