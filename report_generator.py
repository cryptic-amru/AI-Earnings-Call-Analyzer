def generate_report(analysis):

    financials = analysis.get("financial_highlights", {})
    guidance = analysis.get("guidance", {})
    confidence = analysis.get("confidence", {})

    report = f"""
============================================================
{analysis.get("company", "Unknown").upper()}
{analysis.get("quarter", "Unknown")}
============================================================

📊 FINANCIAL HIGHLIGHTS

Revenue: {financials.get("revenue", "Not Mentioned")}
Revenue Growth: {financials.get("revenue_growth", "Not Mentioned")}
EBITDA: {financials.get("ebitda", "Not Mentioned")}
EBITDA Margin: {financials.get("ebitda_margin", "Not Mentioned")}
Operating Margin: {financials.get("operating_margin", "Not Mentioned")}
EPS: {financials.get("eps", "Not Mentioned")}
PAT: {financials.get("pat", "Not Mentioned")}
PAT Growth: {financials.get("pat_growth", "Not Mentioned")}
Order Inflow: {financials.get("order_inflow", "Not Mentioned")}
Order Book: {financials.get("order_book", "Not Mentioned")}
Free Cash Flow: {financials.get("free_cash_flow", "Not Mentioned")}

============================================================

🚀 GROWTH DRIVERS
"""

    growth_drivers = analysis.get("growth_drivers", [])

    if growth_drivers:
        for point in growth_drivers[:5]:
            report += f"\n• {point}"
    else:
        report += "\nNot Mentioned"

    report += "\n\n============================================================"
    report += "\n\n⚠ HEADWINDS"

    headwinds = analysis.get("headwinds", [])

    if headwinds:
        for point in headwinds[:5]:
            report += f"\n• {point}"
    else:
        report += "\nNot Mentioned"

    report += f"""

============================================================

📊 MANAGEMENT SENTIMENT

{analysis.get("sentiment", "Not Mentioned")}

============================================================

💰 CAPITAL ALLOCATION

{analysis.get("capital_allocation", "Not Mentioned")}

============================================================

🎯 GUIDANCE
"""

    if isinstance(guidance, dict):

        report += f"""

Revenue Growth: {guidance.get("revenue_growth", "Not Mentioned")}
Order Growth: {guidance.get("order_growth", "Not Mentioned")}
Margin Target: {guidance.get("margin_target", "Not Mentioned")}
Working Capital: {guidance.get("working_capital", "Not Mentioned")}
"""

        other = guidance.get("other", [])

        if other:
            report += "\nOther Guidance:\n"

            for item in other[:5]:
                report += f"\n• {item}"

    else:
        report += f"\n{guidance}"

    report += "\n\n============================================================"
    report += "\n\n📈 BULL CASE"

    bull_case = analysis.get("bull_case", [])

    if bull_case:
        for point in bull_case[:5]:
            report += f"\n• {point}"
    else:
        report += "\nNot Mentioned"

    report += "\n\n============================================================"
    report += "\n\n📉 BEAR CASE"

    bear_case = analysis.get("bear_case", [])

    if bear_case:
        for point in bear_case[:5]:
            report += f"\n• {point}"
    else:
        report += "\nNot Mentioned"

    report += f"""

============================================================

💡 INVESTMENT TAKEAWAY

{analysis.get("takeaway", "Not Mentioned")}

============================================================

🎯 AI CONFIDENCE
"""

    if isinstance(confidence, dict):

        report += f"""

Score: {confidence.get("score", "Unknown")}

Reason:

{confidence.get("reason", "Not Mentioned")}
"""

    else:
        report += f"\n{confidence}"

    report += """

============================================================
"""

    return report