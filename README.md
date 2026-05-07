# 📸 Receipt & QR Photo Purger

Stop letting old receipts and QR codes clutter your photo gallery. This script scans your image folders and moves potential "clutter" photos into a separate folder for you to review and delete.

## 🚀 How it works
The script uses **OCR (Optical Character Recognition)** and **QR Decoding** to identify:
1.  **Receipts**: Photos containing keywords like "Total", "Amount", "Tax", or "Transaction".
2.  **QR Codes**: Any screenshot or photo that contains a scannable QR code.

## 📦 Installation

This script requires a few external tools to "read" the text in your photos.

### 1. Install System Dependencies (Required)
**On Mac (using Homebrew):**
```bash
brew install tesseract zbar
```

**On Windows:**
1.  Download and install **[Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki)**.
2.  Add the Tesseract installation folder to your System PATH.

### 2. Install Python Libraries
```bash
pip install pytesseract pyzbar Pillow
```

## ⚡ Usage

1.  **Test it safely** (Dry Run):
    ```bash
    python src/purger.py ~/Pictures/MyGallery --dry-run
    ```
2.  **Run it for real**:
    ```bash
    python src/purger.py ~/Pictures/MyGallery
    ```

Any detected files will be moved to:
`~/Pictures/MyGallery/Review_For_Deletion/`

## ✨ Features
- **Privacy Focused**: Everything runs locally on your machine. No photos are uploaded to any server.
- **Smart Detection**: Looks for common merchant and financial keywords.
- **Safe Moving**: Doesn't delete anything! It just moves files to a review folder so you can have the final say.
- **Collision Protection**: Automatically renames files if there's a name conflict in the review folder.

## 📄 License
MIT
