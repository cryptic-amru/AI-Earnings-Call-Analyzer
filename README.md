<p align="center">
  <img src="screenshots/banner.png" width="100%">
</p>

# 🤖 AI Earnings Call Analyzer

### AI-powered Equity Research Automation using Google Gemini

Transform earnings call transcripts into institutional-quality equity research reports and automatically compare consecutive quarters to identify changes in business performance, guidance, and investment outlook.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini_2.5_Flash-orange)
![License](https://img.shields.io/badge/License-MIT-green)


---

# Overview

AI Earnings Call Analyzer is an end-to-end financial research automation tool that converts unstructured earnings call transcripts into structured institutional-style equity research reports.

Instead of manually reading lengthy transcripts, the application automatically extracts:

- Financial Highlights
- Management Guidance
- Growth Drivers
- Headwinds
- Bull Case
- Bear Case
- Capital Allocation
- Investment Takeaway

The project also generates **Quarter-over-Quarter (QoQ) comparisons**, enabling investors and analysts to quickly identify changes in company performance, management outlook, and business risks.

---

# Features

### Earnings Call Analysis

- Extract text from PDF earnings call transcripts
- Clean and preprocess transcripts
- Split large transcripts into AI-friendly chunks
- Generate institutional-quality earnings reports using Google Gemini 2.5 Flash
- Export reports in:
  - JSON
  - Markdown

---

### Extracted Insights

- Financial Highlights
- Revenue & Profitability
- Order Book & Order Inflow
- Management Guidance
- Growth Drivers
- Headwinds
- Bull Case
- Bear Case
- Capital Allocation
- Investment Takeaway
- AI Confidence Score

---

### Quarter-over-Quarter Comparison

Compare two earnings reports and automatically identify:

- Executive Summary
- Financial Performance Changes
- Guidance Changes
- Management Sentiment
- New Growth Drivers
- New Risks
- Bull Case Changes
- Bear Case Changes
- Overall Investment View

---

# Workflow

```
PDF Earnings Transcript
          │
          ▼
      PDF Reader
          │
          ▼
 Transcript Cleaning
          │
          ▼
 Transcript Chunking
          │
          ▼
 Google Gemini 2.5 Flash
          │
          ▼
 Structured JSON Extraction
          │
          ▼
 Financial Analysis
          │
          ▼
 Markdown Report Generation
          │
          ▼
 JSON + Markdown Export
          │
          ▼
 Quarter-over-Quarter Comparison
```

---

# Project Structure

```
AI-Earnings-Call-Analyzer/

│
├── transcripts/
├── outputs/
├── screenshots/
│
├── analyzer.py
├── chunker.py
├── cleaner.py
├── compare.py
├── exporter.py
├── llm.py
├── main.py
├── metadata.py
├── parser.py
├── pdf_reader.py
├── prompts.py
├── report_generator.py
├── run_comparison.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Screenshots

## Earnings Report

<p align="center">
<img src="screenshots/earnings_report.png" width="900">
</p>

---

## Quarter-over-Quarter Comparison

<p align="center">
<img src="screenshots/qoq_comparison.png" width="900">
</p>

---

# Installation

Clone the repository

```bash
git clone https://github.com/cryptic-amru/AI-Earnings-Call-Analyzer.git
```

Move into the project

```bash
cd AI-Earnings-Call-Analyzer
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Usage

## Generate an Earnings Report

Place an earnings call transcript PDF inside the `transcripts` folder.

Example:

```
Larsen and Toubro Q2 FY26.pdf
```

Run:

```bash
python main.py
```

Generated outputs:

- JSON analysis
- Markdown report

saved automatically inside the `outputs` folder.

---

## Generate a QoQ Comparison

After generating reports for two consecutive quarters:

```
outputs/

Larsen_and_Toubro_Q1_FY26.json

Larsen_and_Toubro_Q2_FY26.json
```

Run:

```bash
python run_comparison.py
```

A Quarter-over-Quarter comparison report will automatically be generated.

---

# Technologies Used

- Python
- Google Gemini 2.5 Flash API
- PyMuPDF
- python-dotenv
- JSON
- Markdown

---

## Performance Validation

The analyzer was benchmarked against 45 pages of Larsen & Toubro earnings call transcripts covering Q1 and Q2 FY26.

| Benchmark | Result |
|---|---|
| Earnings call transcripts analyzed | 2 |
| Transcript pages processed | 45 |
| Core financial KPIs correctly extracted | 14/14 |
| Core KPI numerical accuracy | 100% |
| Broader financial and guidance field accuracy | 88% (22/25) |

---

### Known Limitations

- Potential misclassification of accounting metrics, such as operating cash flow and free cash flow.
- Occasional ambiguity between consolidated and segment-level financial metrics.
- Benchmark results are based on one company across two quarters and may not generalize to other companies.

---

# Future Improvements

Potential future enhancements include:

- Streamlit Web Application
- Interactive Financial Dashboard
- Multi-quarter Trend Analysis
- Peer Company Comparison
- Automatic Earnings Transcript Download
- Financial Charts & Visualizations
- Support for Multiple LLM Providers

---

# Limitations

- Tested on a small sample (Larsen & Toubro Q1 and Q2 FY26); not yet validated across sectors or company types.
- Extracted figures are LLM-generated and have not been systematically checked against source filings. Always verify against the original transcript.
- Transcripts are split into fixed 8,000-character chunks with no overlap, so a chunk boundary can cut a sentence in half.
- Company and quarter are read from the PDF filename, so files must be named like `Company Name Q2 FY26.pdf`.
- Runs on the Gemini free tier, so large batches can hit rate limits.
  
---

# Disclaimer

This project is intended solely for educational and research purposes.

The generated reports should not be interpreted as financial or investment advice.

---

# Author

**Amrutaansh Agarwal**

BBA Finance Graduate  
CFA Level II Candidate  
Aspiring Equity Research & Investment Professional
