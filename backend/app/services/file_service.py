import json
import os


def save_metadata(video_id, metadata):

    os.makedirs("data/metadata", exist_ok=True)

    filepath = f"data/metadata/{video_id}.json"

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4, ensure_ascii=False)

    print(f"Metadata saved to {filepath}")

def save_transcript(video_id, transcript):

    os.makedirs("data/transcripts", exist_ok=True)

    filepath = f"data/transcripts/{video_id}.json"

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(transcript, file, indent=4, ensure_ascii=False)

    print(f"Transcript saved to {filepath}")

if __name__ == "__main__":

    sample_metadata = {
        "title": "Python Tutorial",
        "author": "CodeWithHarry"
    }

    sample_transcript = {
        "full_text": "Hello everyone Welcome",
        "segments": [
            {
                "text": "Hello everyone",
                "start": 0.5
            }
        ]
    }

    save_metadata("test123", sample_metadata)

    save_transcript("test123", sample_transcript)        