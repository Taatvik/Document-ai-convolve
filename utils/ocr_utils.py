from paddleocr import PaddleOCR  # type: ignore

ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en",
    enable_mkldnn=False
)
def extract_text_from_image(image_path):
    result = ocr.ocr(image_path)

    lines = []

    if not result or not result[0]:
        return lines

    for block in result[0]:
        lines.append(block[1][0])

    return lines
