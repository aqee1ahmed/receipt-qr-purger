import os
import shutil
from pathlib import Path

# Try to import dependencies, handle gracefully if missing
try:
    from PIL import Image
    import pytesseract
    from pyzbar.pyzbar import decode
    DEPENDENCIES_INSTALLED = True
except ImportError:
    DEPENDENCIES_INSTALLED = False

# --- CONFIGURATION ---
# Keywords that suggest an image is a receipt
RECEIPT_KEYWORDS = [
    "total", "subtotal", "tax", "amount", "received", "order", 
    "receipt", "transaction", "merchant", "invoice", "visa", 
    "mastercard", "cash", "change", "balance", "price", "qty"
]

# Supported image formats
IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png", ".webp", ".bmp"]

def is_qr_code(image_path):
    """Detects if an image contains a QR code."""
    try:
        data = decode(Image.open(image_path))
        return len(data) > 0
    except Exception:
        return False

def is_receipt(image_path):
    """Detects if an image is likely a receipt using OCR."""
    try:
        # Perform OCR on the image
        text = pytesseract.image_to_string(Image.open(image_path)).lower()
        
        # Check if any keyword exists in the text
        for keyword in RECEIPT_KEYWORDS:
            if keyword in text:
                return True, keyword
        return False, None
    except Exception as e:
        # If tesseract is not installed or errors, we log and skip
        return False, str(e)

def purge_photos(target_path, dry_run=False):
    if not DEPENDENCIES_INSTALLED:
        print("❌ Error: Missing dependencies. Please run:")
        print("   pip install pytesseract pyzbar Pillow")
        print("   (Note: You also need the 'tesseract' and 'zbar' binaries installed on your OS)")
        return

    target = Path(target_path).expanduser().resolve()
    if not target.exists():
        print(f"❌ Error: Path '{target}' not found.")
        return

    review_folder = target / "Review_For_Deletion"
    qr_folder = review_folder / "QR_Codes"
    receipt_folder = review_folder / "Receipts"

    print(f"🔍 Scanning: {target}")
    if dry_run:
        print("🧪 DRY RUN MODE - No files will be moved.\n")

    found_count = 0

    for item in target.iterdir():
        if item.is_dir() or item.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        reason = ""
        move_to = None

        # Check for QR Code first (usually faster)
        if is_qr_code(item):
            reason = "Contains QR Code"
            move_to = qr_folder
        else:
            # Check for Receipt keywords
            likely_receipt, keyword = is_receipt(item)
            if likely_receipt:
                reason = f"Receipt keyword found ('{keyword}')"
                move_to = receipt_folder

        if move_to:
            found_count += 1
            if dry_run:
                print(f"   [WILL MOVE] {item.name} -> {reason}")
            else:
                move_to.mkdir(parents=True, exist_ok=True)
                dest_path = move_to / item.name
                
                # Collision handling
                if dest_path.exists():
                    dest_path = move_to / f"{item.stem}_dup{item.suffix}"
                
                shutil.move(str(item), str(dest_path))
                print(f"   🚩 Flagged: {item.name} ({reason})")

    print("\n---")
    print(f"🏁 Done! Found {found_count} items to review.")
    if found_count > 0:
        if dry_run:
            print("🧪 Dry run complete. Run without --dry-run to move files.")
        else:
            print(f"📂 Items moved to: {review_folder}")
    else:
        print("✨ No receipts or QR codes detected.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Receipt & QR Photo Purger")
    parser.add_argument("path", help="Path to scan for photos")
    parser.add_argument("--dry-run", action="store_true", help="Preview moves without acting")
    
    args = parser.parse_args()
    purge_photos(args.path, dry_run=args.dry_run)
