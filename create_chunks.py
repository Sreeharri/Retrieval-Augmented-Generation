import whisper
import json
import os

# Load the Whisper model
model = whisper.load_model("large-v2")

# Define the audio file you want to process
audio_file = "4_dsa.mp3"
audio_path = os.path.join("audios", audio_file)

# Extract number and title from filename
number, title = audio_file.split("_")
title = title[:-4]  # remove ".mp3"

print(number, title)

# Transcribe the single audio file
result = model.transcribe(
    audio=audio_path,
    language="en",
    task="translate",
    word_timestamps=False
)

# Create chunks with metadata
chunks = []
for segment in result["segments"]:
    chunks.append({
        "number": number,
        "title": title,
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    })

chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

# Make sure output folder exists
os.makedirs("jsons", exist_ok=True)

# Save the result as JSON
output_path = os.path.join("jsons", f"{audio_file}.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=2)

print(f"✅ Transcription complete: {output_path}")
