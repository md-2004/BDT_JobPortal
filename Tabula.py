from pdfminer.high_level import extract_text
import os

pdf_path = "input/Sample.pdf"
output_path = "output/pdfminer_output.txt"

os.makedirs("output", exist_ok=True)

text = extract_text(pdf_path)

with open(output_path, "w", encoding="utf-8") as output:
    output.write(text)

print("Extraction completed.")
print("Output:", output_path)
