# Secure PDF Preview System

This project allows you to securely preview PDF documents by showing **only the first 3 pages and the last page**. Full PDFs are not exposed.

## Features

- Truncated PDF previews
- Local web server to serve previews
- QR code with company logo for easy access
- Confidential document access on LAN

## Requirements

- Python 3.x
- PyPDF2
- qrcode
- pillow

Install dependencies:

```bash
pip install -r requirements.txt


Place your PDFs in the folder specified in secure_pdf_preview_with_logo.py.

Place your company logo in the same folder.

Run the script: python3 secure_pdf_preview_with_logo.py





