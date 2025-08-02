import os
import replicate
from dotenv import load_dotenv
from prompt_builder import build_prompt

# API-Key aus .env laden
load_dotenv()

def generate_image(prompt: str) -> str:
    output = replicate.run(
        "lucataco/sdxl-lightning-multi-controlnet:d5116b11698b41d34c322cbd7b0bf068015e47831af0527de7a178dc59c5f2ee",
        input={
            "prompt": prompt,
            "width": 768,
            "height": 768,
            "num_inference_steps": 4,
            "guidance_scale": 3.5
        }
    )
    return output[0]

if __name__ == "__main__":
    # Beispiel für Prompt
    pose = "lying face down"
    tone = "resigned"
    obj = "empty wallet"

    prompt = build_prompt(pose, tone, obj)
    url = generate_image(prompt)

    print("✅ Dein Meme ist fertig:")
    print(url)
