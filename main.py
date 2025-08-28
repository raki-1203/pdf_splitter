import fitz  # PyMuPDF
from pathlib import Path


def split_pdf_in_half(pdf_path):
    pdf_document = fitz.open(pdf_path)
    total_pages = pdf_document.page_count
    mid = 2409

    output_dir = Path(pdf_path).parent
    base_name = Path(pdf_path).stem

    # 앞쪽 절반 저장
    first_half = fitz.open()
    first_half.insert_pdf(pdf_document, from_page=0, to_page=mid - 1)
    first_half.save(output_dir / f"{base_name}_part1.pdf")

    # 뒤쪽 절반 저장
    second_half = fitz.open()
    second_half.insert_pdf(pdf_document, from_page=mid, to_page=total_pages - 1)
    second_half.save(output_dir / f"{base_name}_part2.pdf")


def main():
    document_path = Path("document")
    pdf_file = document_path / "azure-ai-foundry.pdf"

    split_pdf_in_half(pdf_file)


if __name__ == "__main__":
    main()
