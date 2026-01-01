# Converts all videos in "videos" folder to mp3 files with numbered names

import os
import subprocess

# Folders
input_folder = "videos"
output_folder = "audios"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Get all files inside videos folder
files = sorted(os.listdir(input_folder))

# Loop through each video file
for index, file in enumerate(files, start=1):
    # Only process common video formats
    if not file.lower().endswith((".mp4", ".webm", ".mov", ".avi", ".mkv")):
        continue

    # Get filename without extension
    base_name = os.path.splitext(file)[0]

    # Define input/output paths
    input_path = os.path.join(input_folder, file)
    output_path = os.path.join(output_folder, f"{index}_{base_name}.mp3")

    # Skip if already converted
    if os.path.exists(output_path):
        print(f"Skipping {file} (already converted)")
        continue

    # Show progress
    print(f"Converting {index}: {file} → {output_path}")

    # Convert using ffmpeg
    subprocess.run(["ffmpeg", "-i", input_path, "-q:a", "0", "-map", "a", output_path])

print("\n✅ All videos processed successfully!")
 