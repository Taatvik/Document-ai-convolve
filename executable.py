from utils.ocr_utils import extract_text_from_image

text = extract_text_from_image("train/172427893_3_pg11.png")
print(text[:1500])
