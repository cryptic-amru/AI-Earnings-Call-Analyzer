import os
from pdf_reader import read_pdf
from cleaner import clean_transcript
from chunker import chunk_text
from llm import summarize_chunk, merge_summaries
from parser import parse_response
from report_generator import generate_report
from analyzer import analyze
from exporter import save_json, save_markdown
from metadata import extract_metadata



def main():
    transcript_folder = "transcripts"

    pdf_files = [
        file for file in os.listdir(transcript_folder)
        if file.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print("No PDF files found.")
        return

    for pdf_file in pdf_files:

        print("\n" + "=" * 60)
        print(f"Processing: {pdf_file}")
        print("=" * 60)

        file_path = os.path.join(transcript_folder, pdf_file)
        company_name, quarter_name = extract_metadata(file_path)

        transcript = read_pdf(file_path)

        if transcript is None:
            continue
        cleaned_text = clean_transcript(transcript)
        print(f"Transcript cleaned successfully!")
        
        chunks = chunk_text(cleaned_text, chunk_size=8000) 
        print(f"Number of chunks: {len(chunks)}")
        
        all_summaries = []

        for index, chunk in enumerate(chunks):

            print(f"Processing chunk {index + 1} of {len(chunks)}...")

            summary = summarize_chunk(chunk)

            if summary is not None:
                all_summaries.append(summary)

        if not all_summaries:
            print("No summaries were generated.")
            continue

        print("\nAll chunks processed successfully!")

        combined_summary = "\n\n".join(all_summaries)

        print("Generating final report...")

        final_summary = merge_summaries(combined_summary)

        if final_summary is None:
            print("Failed to generate final summary.")
            continue

        data = parse_response(final_summary)
        
        if data is None:
            print("Failed to parse response.")
            continue
        
        data["company"] = company_name
        data["quarter"] = quarter_name

        analysis = analyze(data)


        report = generate_report(analysis)

        company = str(analysis.get("company", "Unknown")).replace(" ", "_")
        quarter = str(analysis.get("quarter", "Unknown")).replace(" ", "_")

        save_json(data, f"{company}_{quarter}.json")
        print("JSON saved successfully")
        save_markdown(report, f"{company}_{quarter}.md")
        print("Markdown saved successfully")

        print(report)

if __name__ == "__main__":
    main()
