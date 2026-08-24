import os
import tabula
import ocrmypdf

# Force Python/Tabula to use Java 23
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-23"
os.environ["PATH"] = (
    r"C:\Program Files\Java\jdk-23\bin;" + os.environ["PATH"]
)


def extract_tables(pdf_path, output_dir):

    os.makedirs(output_dir, exist_ok=True)

    ocr_pdf_path = os.path.join(
        output_dir,
        "ocr_processed.pdf"
    )

    print("Running OCR...")

    ocrmypdf.ocr(
        pdf_path,
        ocr_pdf_path,
        force_ocr=True
    )

    print("OCR completed. Extracting tables with Tabula...")

    tables = tabula.read_pdf(
        ocr_pdf_path,
        pages="all",
        multiple_tables=True
    )

    output_files = []

    for index, table in enumerate(tables, start=1):

        output_file = os.path.join(
            output_dir,
            f"table_{index}.csv"
        )

        table.to_csv(
            output_file,
            index=False
        )

        output_files.append(output_file)

    return output_files
