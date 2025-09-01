import json
from src.extract_images import pdf_to_images
from src.ocr import extract_ocr_text_with_gpt
from src.summarize import summarize_with_ocr_and_prompt

def main():
    print("Processing Capria Annual Report")

    # Step 1: Convert PDF to images
    images = pdf_to_images("data/Capria Annual Report 2024.pdf")  # Adjust path if needed

    # Step 2: OCR and Summarization
    all_summaries = []

    for i, img in enumerate(images):
        page_number = i + 1
        title = f"Slide {page_number}"

        print(f"\nPage {page_number}: Generating OCR...")
        ocr_text = extract_ocr_text_with_gpt(img, page_number)

        print(f"Page {page_number}: Generating Summary...")
        summary = summarize_with_ocr_and_prompt(img, title, ocr_text)

        all_summaries.append({
            "page": page_number,
            "title": title,
            "summary": summary,
            "ocr": ocr_text
        })

        print(f"Page {page_number} done")
        print(f"Summary:\n{summary}")
        print("-" * 80)

    # Step 3: Save results
    with open("capria_summaries.json", "w", encoding="utf-8") as f:
        json.dump(all_summaries, f, ensure_ascii=False, indent=2)

    print("\n All pages processed and saved to capria_summaries.json")

if __name__ == "__main__":
    main()
