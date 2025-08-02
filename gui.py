import os
import gradio as gr
import random
import requests
import json
import csv
from datetime import datetime
from prompt_builder import build_prompt
from main import generate_image

# --- Setup ---
POSES = [
    "lying face down", "floating mid-air", "standing still",
    "sitting with crossed legs", "hands raised", "one-knee bow", "arms folded"
]

TONES = [
    "resigned", "euphoric", "absent", "focused", "frustrated", "neutral", "mocking"
]

# Ordner zum Speichern vorbereiten
os.makedirs("memes", exist_ok=True)

# Shuffle-Funktion
def shuffle():
    return random.choice(POSES), random.choice(TONES), "", "", 3

# Hauptfunktion
def create_meme(pose, tone, obj, comment, rating):
    prompt = build_prompt(pose, tone, obj)
    image_url = generate_image(prompt)

    # Zeitstempel
    timestamp = datetime.utcnow().isoformat()
    filename = f"{timestamp[:19].replace(':', '-')}_{pose.replace(' ', '_')}_{tone.replace(' ', '_')}.png"
    filepath = os.path.join("memes", filename)

    # Bild lokal speichern
    try:
        response = requests.get(image_url)
        with open(filepath, "wb") as f:
            f.write(response.content)
    except Exception as e:
        print("Fehler beim Bilddownload:", e)

    # CSV speichern
    csv_path = "meme_log.csv"
    csv_exists = os.path.isfile(csv_path)
    entry = {
        "timestamp": timestamp,
        "pose": pose,
        "tone": tone,
        "object": obj,
        "prompt": prompt,
        "image_url": image_url,
        "comment": comment,
        "rating": rating
    }
    with open(csv_path, mode="a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=entry.keys())
        if not csv_exists:
            writer.writeheader()
        writer.writerow(entry)

    # JSONL speichern
    jsonl_path = "meme_log.jsonl"
    with open(jsonl_path, mode="a", encoding="utf-8") as jsonlfile:
        jsonlfile.write(json.dumps(entry, ensure_ascii=False) + "\n")

    return prompt, filepath

# Interface
with gr.Blocks() as demo:
    gr.Markdown("## 🧠 GUY Meme Generator – Test Interface")

    with gr.Row():
        pose = gr.Dropdown(POSES, label="Pose")
        tone = gr.Dropdown(TONES, label="Tone")
        shuffle_btn = gr.Button("🔀 Shuffle")

    object_input = gr.Textbox(label="Object (optional)")
    comment_input = gr.Textbox(label="Initial Comment")
    rating_input = gr.Slider(1, 5, step=1, label="Rating (1–5)", value=3)

    with gr.Row():
        generate_btn = gr.Button("🚀 Generate Meme")
        prompt_output = gr.Textbox(label="Generated Prompt", lines=3)

    image_output = gr.Image(label="Generated Meme", type="filepath")

    # Events
    shuffle_btn.click(fn=shuffle, outputs=[pose, tone, object_input, comment_input, rating_input])
    generate_btn.click(fn=create_meme, inputs=[pose, tone, object_input, comment_input, rating_input],
                       outputs=[prompt_output, image_output])

# Start
if __name__ == "__main__":
    demo.launch()
