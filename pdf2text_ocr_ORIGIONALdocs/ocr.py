import pytesseract
from PIL import Image
import fitz
import io
from docx import Document

# Open the PDF file
pdf_document = "paper2.pdf"

# Initialize PyMuPDF
pdf = fitz.open(pdf_document)

# Create a new Word document
doc = Document()

# Iterate over each page in the PDF
for page_number in range(len(pdf)):
    # Extract images from the page
    images = pdf[page_number].get_images(full=True)

    # Perform OCR on each image
    for img_index, img in enumerate(images):
        # Retrieve the image bytes from the pixmap
        image_bytes = pdf[page_number].get_pixmap().tobytes()
        image = Image.open(io.BytesIO(image_bytes))  # Convert image bytes to PIL Image object
        image_text = pytesseract.image_to_string(image)

        # Add the extracted text to the Word document
        doc.add_paragraph(f"Text extracted from page {page_number + 1}, image {img_index + 1}:\n{image_text}")

# Close the PDF
pdf.close()

# Save the Word document
doc.save("output2.docx")
