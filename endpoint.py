import asyncio
import asyncio
import base64
from pathlib import Path
from runpod_flash import Endpoint, GpuType

# Endpoint (capital E) and GpuType enum, not a string
@Endpoint(
    name="glm-ocr-v2",
    gpu=GpuType.ANY,
    workers=(0, 3),  # tuple not list
    dependencies=[
        "torch",
        "torchvision",          # fixes the error you just hit
        "torchaudio",           # often needed alongside torch
        "accelerate>=0.34.0",   # required for device_map="auto"
        "git+https://github.com/huggingface/transformers.git",  # must be from source
        "glmocr",
        "pillow",
        "sentencepiece",        # tokenizer dependency
        "protobuf",             # tokenizer dependency
    ],
)
async def OCR(imageBase64: str, prompt: str):  # params directly, not request object
    from transformers import AutoProcessor, AutoModelForImageTextToText
    import torch
    import base64
    from PIL import Image
    import io

    MODEL_PATH = "zai-org/GLM-OCR"

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "url": f"data:image/jpeg;base64,{imageBase64}"  # remove the $ sign
                },
                {
                    "type": "text",
                    "text": prompt
                }
            ],
        }
    ]

    processor = AutoProcessor.from_pretrained(MODEL_PATH)
    model = AutoModelForImageTextToText.from_pretrained(
        pretrained_model_name_or_path=MODEL_PATH,
        torch_dtype="auto",
        device_map="auto",
    )

    inputs = processor.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)

    inputs.pop("token_type_ids", None)
    generated_ids = model.generate(**inputs, max_new_tokens=8192)
    output_text = processor.decode(
        generated_ids[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=False
    )

    return {"text": output_text}


async def main():
    # Load a test image and convert to base64
    image_path = "test.png"  # replace with your image path
    image_bytes = Path(image_path).read_bytes()
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    print(f"Sending image: {image_path}")
    print("Running OCR...")

    result = await OCR(
        imageBase64=image_base64,
        prompt="Table Recognition:"
    )

    print("Result:")
    print(result["text"])

asyncio.run(main())