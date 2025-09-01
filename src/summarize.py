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

def summarize_with_ocr_and_prompt(image: Image.Image, title: str, ocr_text: str) -> str:
    img_b64 = encode_image(image)

    prompt = (
        f"Slide Title: {title}\n\n"
        f"Raw OCR Text:\n{ocr_text}\n\n"
        "You are an expert business analyst summarizing a slide from a professional impact report.\n"
        "Summarize all useful content as bullet points only.\n\n"
        "Include only what is actually visible and meaningful on the slide, such as:\n"
        "- Key messages or insights\n"
        "- Metrics, KPIs, percentages, or financial figures\n"
        "- Country or region names\n"
        "- Company, fund, or program names\n"
        "- Information shown in charts, graphs, or tables (include values if visible)\n"
        "- Section titles, quotes, or callouts\n\n"
        "Do not mention anything that is not found. Do not say things like 'No data found' or 'No graphs present'. "
        "Do not use bold, numbered lists, or formatting. Just clean, factual bullet points."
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

def summarize_with_ocr_and_prompt(image: Image.Image, title: str, ocr_text: str) -> str:
    img_b64 = encode_image(image)

    prompt = (
        f"Slide Title: {title}\n\n"
        f"Raw OCR Text:\n{ocr_text}\n\n"
        "You are an expert business analyst summarizing a slide from a professional impact report.\n"
        "Summarize all useful content as bullet points only.\n\n"
        "Include only what is actually visible and meaningful on the slide, such as:\n"
        "- Key messages or insights\n"
        "- Metrics, KPIs, percentages, or financial figures\n"
        "- Country or region names\n"
        "- Company, fund, or program names\n"
        "- Information shown in charts, graphs, or tables (include values if visible)\n"
        "- Section titles, quotes, or callouts\n\n"
        "Do not mention anything that is not found. Do not say things like 'No data found' or 'No graphs present'. "
        "Do not use bold, numbered lists, or formatting. Just clean, factual bullet points."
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
