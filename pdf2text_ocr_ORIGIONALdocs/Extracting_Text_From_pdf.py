import fitz  # PyMuPDF

def pdf_to_text(pdf_path, text_path):
    # Open the PDF file
    pdf_document = fitz.open(pdf_path)

    # Initialize an empty string to store extracted text
    text = ""

    # Iterate through each page in the PDF
    for page_number in range(5,7):
        page = pdf_document.load_page(page_number)
        text += page.get_text()

    # Close the PDF document
    pdf_document.close()

    # Write the extracted text to a text file
    with open(text_path, "w", encoding="utf-8") as text_file:
        text_file.write(text)

# Example usage:
pdf_file = "compressed hpe doc.pdf"
text_file = "output_test.txt"
pdf_to_text(pdf_file, text_file)
print("Text extracted from PDF and saved to:", text_file)
