import assemblyai as aai
import os
import requests
import pandas as pd
import re

# 🔹 Step 1: Set up AssemblyAI API Key
API_KEY = "fd9b0f0712de418f921d3544afd50a94"
aai.settings.api_key = API_KEY

# 🔹 Step 2: Define file paths
file_paths = [
    r"C:\Users\batkm\Documents\Github\2024-25c-fai2-adsai-MichalBatkowski1232079\Datalab tasks\task 2\sondy_fixed.mp3",
    r"C:\Users\batkm\Documents\Github\2024-25c-fai2-adsai-MichalBatkowski1232079\Datalab tasks\task 2\teksty_fixed.mp3"
]


file_paths = [os.path.normpath(p) for p in file_paths]  # Normalize paths for Windows

# 🔹 Step 3: Upload MP3 file to AssemblyAI
def upload_file(filepath):
    """Uploads an MP3 file to AssemblyAI and returns the upload URL."""
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"❌ File not found: {filepath}")

    headers = {'authorization': API_KEY}
    with open(filepath, "rb") as f:
        response = requests.post("https://api.assemblyai.com/v2/upload", headers=headers, files={"file": f})

    if response.status_code == 200:
        upload_url = response.json()["upload_url"]
        print(f"✅ File uploaded successfully: {filepath}")
        return upload_url
    else:
        raise Exception(f"❌ File upload failed: {response.json()}")

# 🔹 Step 4: Request transcription
def request_transcription(upload_url):
    """Requests transcription from AssemblyAI."""
    
    print("📝 Requesting transcription...")

    config = aai.TranscriptionConfig(language_code="pl")  # Set to Polish
    transcriber = aai.Transcriber()
    transcript = transcriber.transcribe(upload_url, config=config)

    if transcript.status == aai.TranscriptStatus.error:
        raise Exception(f"❌ Transcription failed: {transcript.error}")

    print("✅ Transcription completed.")
    return transcript.text

# 🔹 Step 5: Save transcription to CSV
def save_transcription_to_csv(text, output_file):
    """Splits transcription into sentences and saves to CSV."""
    
    # Split sentences using `.`, `?`, and `!`
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Convert to DataFrame
    df = pd.DataFrame({"Transcription": sentences})

    # Save to CSV
    df.to_csv(output_file, index=False, encoding="utf-8")

    print(f"✅ Transcription saved to: {output_file}\n")

# 🔹 Step 6: Process each file
def main():
    """Uploads MP3, transcribes, and saves output for each file."""
    
    for file_path in file_paths:
        try:
            print(f"\n🚀 Processing: {file_path}")
            
            # Upload file
            upload_url = upload_file(file_path)
            
            # Request transcription
            transcription_text = request_transcription(upload_url)
            
            # Save to CSV
            output_csv = file_path.replace(".mp3", "_assembly_pl.csv")
            save_transcription_to_csv(transcription_text, output_csv)
        
        except Exception as e:
            print(f"❌ Error processing {file_path}: {e}")

# 🔹 Step 7: Run the script
if __name__ == "__main__":
    main()
