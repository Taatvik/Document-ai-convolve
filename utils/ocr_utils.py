from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang='en')

def extract_text_from_image(image_path):
    result = ocr.ocr(image_path)
    text_lines = []
    for line in result:
        for word in line:
            text_lines.append(word[1][0])
    return "\n".join(text_lines)
