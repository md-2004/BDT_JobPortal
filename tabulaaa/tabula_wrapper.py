from wrappers.tabula_wrapper import extract_tables


PDF_PATH = "input/sample.pdf"
OUTPUT_DIR = "output/tabula"


print("Starting Tabula + OCR test...")

try:
    files = extract_tables(
        PDF_PATH,
        OUTPUT_DIR
    )

    print("\nTabula + OCR extraction completed.")

    print(f"Tables extracted: {len(files)}")

    for file in files:
        print(f"Output: {file}")

except Exception as e:
    print(f"\nError occurred: {e}")
