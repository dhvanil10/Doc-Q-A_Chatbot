from openai import OpenAI
from PIL import Image
from io import BytesIO
import base64
from .config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def encode_image(image: Image.Image):
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def extract_ocr_text_with_gpt(image: Image.Image, page_number: int) -> str:
    img_b64 = encode_image(image)

    prompt = (
        f"This is page {page_number} of a PDF document.\n"
        "Extract all visible text from the image as accurately as possible.\n"
        "Output only the raw text in reading order without summarizing or skipping anything.\n"
        "This is a pure OCR task — do not generate bullet points, titles, or conclusions."
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{img_b64}"}},
                    {"type": "text", "text": prompt}
                ]
            }
        ]
    )

    return response.choices[0].message.content.strip()
