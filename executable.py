print("PROGRAM STARTED")

from utils.ocr_utils import extract_text_from_image

print("IMPORT OK")

image_path = "train/172427893_3_pg11.png"

lines = extract_text_from_image(image_path)

print("TYPE:", type(lines))
print("LINES COUNT:", len(lines))

print("\n--- OCR OUTPUT ---")
for line in lines:
    print(line)

print("PROGRAM ENDED")