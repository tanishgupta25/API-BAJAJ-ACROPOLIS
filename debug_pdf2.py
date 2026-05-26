import requests
import pdfplumber

with pdfplumber.open("sales_data.pdf") as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        print(f"\n=== Page {i+1} ===")
        if text:
            print(text[:2000])
        else:
            print("(no text)")
        # Check for images
        print(f"Images: {len(page.images)}")
