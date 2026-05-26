import requests
import pdfplumber

api_url = "https://bfhldevapigw.healthrx.co.in/memgraph-visualization/get-dataset"
resp = requests.get(api_url)
drive_url = resp.json()["data"]["url"]
file_id = drive_url.split("/d/")[1].split("/")[0]
download_url = f"https://drive.google.com/uc?export=download&id={file_id}"
pdf_response = requests.get(download_url)
with open("sales_data.pdf", "wb") as f:
    f.write(pdf_response.content)

with pdfplumber.open("sales_data.pdf") as pdf:
    print(f"Total pages: {len(pdf.pages)}")
    for i, page in enumerate(pdf.pages):
        table = page.extract_table()
        if table:
            print(f"\n--- Page {i+1} ---")
            print(f"Rows: {len(table)}")
            for j, row in enumerate(table[:5]):
                print(f"  Row {j}: {row}")
            if len(table) > 5:
                print(f"  ... ({len(table)-5} more rows)")
        else:
            print(f"\n--- Page {i+1}: No table found ---")
            # Try extract_tables
            tables = page.extract_tables()
            print(f"  extract_tables found: {len(tables)} tables")
            for ti, t in enumerate(tables):
                print(f"  Table {ti}: {len(t)} rows")
                for row in t[:3]:
                    print(f"    {row}")
