import os
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter
import http.server
import socketserver
import socket
import qrcode
from PIL import Image

# -----------------------------
# 1️⃣ Configuration
# -----------------------------
FOLDER_PATH = "/media/heritage-foundation/Seagate Hub/office_server/Showcase_10/Pustimarg Ke Granth"
PREVIEW_FOLDER = Path(FOLDER_PATH) / "previews"
PORT = 8000
PREVIEW_FOLDER.mkdir(exist_ok=True)

# Company logo path
LOGO_PATH = "/home/heritage-foundation/Office/first_last/logo.jpeg" 

# -----------------------------
# 2️⃣ Create truncated preview PDFs
# -----------------------------
pdf_files = [f for f in os.listdir(FOLDER_PATH) if f.lower().endswith(".pdf")]

for pdf_file in pdf_files:
    original_pdf = Path(FOLDER_PATH) / pdf_file
    preview_pdf = PREVIEW_FOLDER / pdf_file

    if preview_pdf.exists():
        continue  # skip if already created

    try:
        reader = PdfReader(str(original_pdf))
        writer = PdfWriter()

        total_pages = len(reader.pages)
        # Add first 3 pages
        for i in range(min(3, total_pages)):
            writer.add_page(reader.pages[i])
        # Add last page
        if total_pages > 3:
            writer.add_page(reader.pages[-1])

        # Save preview PDF
        with open(preview_pdf, "wb") as f:
            writer.write(f)

        print(f"✅ Preview created for {pdf_file}")

    except Exception as e:
        print(f"⚠️ Failed to create preview for {pdf_file}: {e}")

# -----------------------------
# 3️⃣ Generate HTML index page
# -----------------------------
html_file = Path(FOLDER_PATH) / "index.html"
pdf_list_items = ""

for pdf_file in pdf_files:
    pdf_list_items += f'<li><a href="previews/{pdf_file}" target="_blank">{pdf_file}</a></li>'

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Secure PDF Previews</title>
<style>
body {{ font-family: Arial, sans-serif; padding: 30px; background: #f4f4f4; }}
h1 {{ color: #2c3e50; }}
ul {{ list-style: none; padding: 0; }}
li {{ margin: 10px 0; }}
a {{ text-decoration: none; color: #0066cc; font-size: 18px; }}
a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<h1> Showcase 10 </h1>
<p>Each preview contains only the first 3 pages and the last page of the document.</p>
<ul>
{pdf_list_items}
</ul>
</body>
</html>
"""

with open(html_file, "w") as f:
    f.write(html_content)

print(f"✅ HTML index generated: {html_file}")

# -----------------------------
# 4️⃣ Generate QR code with logo
# -----------------------------
# Get local IP
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
local_ip = s.getsockname()[0]
s.close()

index_url = f"http://{local_ip}:{PORT}/index.html"

# Generate QR
qr = qrcode.QRCode(
    version=4,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)
qr.add_data(index_url)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

# Add logo
if os.path.exists(LOGO_PATH):
    logo = Image.open(LOGO_PATH)
    qr_width, qr_height = qr_img.size
    logo_size = int(qr_width * 0.25)
    logo = logo.resize((logo_size, logo_size))
    pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
    qr_img.paste(logo, pos, mask=logo if logo.mode == "RGBA" else None)

qr_img.save("Showcase_10.png")
print(f"✅ QR code with logo saved as Showcase_10.png")
print(f"👉 Scan to open: {index_url}")

# -----------------------------
# 5️⃣ Start local HTTP server
# -----------------------------
os.chdir(FOLDER_PATH)
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"🚀 Serving '{FOLDER_PATH}' at {index_url}")
    print("Press CTRL+C to stop the server.")
    httpd.serve_forever()
