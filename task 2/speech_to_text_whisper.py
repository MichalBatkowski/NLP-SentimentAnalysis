import whisper
import pandas as pd
import os
import torch
import re

# Ensure CUDA is being used
if torch.cuda.is_available():
    device = "cuda"
else:
    device = "cpu"

print(f"Using device: {device}")

# Load Whisper model (you can change "medium" to another model)
model = whisper.load_model("medium").to(device)

# Define your MP3 file paths
file_paths = [r"C:\Users\batkm\Documents\Github\2024-25c-fai2-adsai-MichalBatkowski1232079\Datalab tasks\task 2\sondy.mp3"
              , r"C:\Users\batkm\Documents\Github\2024-25c-fai2-adsai-MichalBatkowski1232079\Datalab tasks\task 2\teksty.mp3"]  
file_paths = [os.path.normpath(p) for p in file_paths]  # Normalize paths for Windows

# Transcribe each file
for file_path in file_paths:
    print(f"Transcribing: {file_path}...")

    try:
        # Transcribe with Polish language explicitly set
        result = model.transcribe(file_path, language="pl")

        # Split into sentences
        transcription = result["text"]
        sentences = re.split(r'(?<=[.!?])\s+', transcription)

        # Convert to DataFrame
        df = pd.DataFrame({"Transcription": sentences})

        # Save to CSV
        output_csv = file_path.replace(".mp3", "_pl.csv")
        df.to_csv(output_csv, index=False, encoding="utf-8")

        print(f"✅ Transcription saved to: {output_csv}\n")
    except Exception as e:
        print(f"❌ Error processing {file_path}: {e}")
