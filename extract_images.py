import pdfplumber
from PIL import Image
import io
import os

# Extract images from each page
with pdfplumber.open("sales_data.pdf") as pdf:
    for i, page in enumerate(pdf.pages):
        # Convert page to image
        img = page.to_image(resolution=300)
        img_path = f"page_{i+1}.png"
        img.save(img_path)
        print(f"Saved {img_path}")
