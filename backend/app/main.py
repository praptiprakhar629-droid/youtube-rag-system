from fastapi import FastAPI

from app.utils.validators import is_valid_youtube_url

from app.services.youtube_service import (
    extract_video_id,
    get_video_info
)

from app.services.transcript_service import (
    get_transcript,
    clean_transcript
)

from app.services.file_service import (
    save_metadata,
    save_transcript
)

# Create FastAPI application
app = FastAPI()


@app.post("/process-video")
def process_video(url: str):

    # Step 1: Validate URL
    if not is_valid_youtube_url(url):
        return {
            "status": "error",
            "message": "Invalid YouTube URL"
        }

    # Step 2: Extract Video ID
    video_id = extract_video_id(url)

    # Step 3: Fetch Metadata
    metadata = get_video_info(url)

    # Step 4: Fetch Transcript
    transcript = get_transcript(video_id)

    # Step 5: Clean Transcript
    cleaned_transcript = clean_transcript(transcript)

    # Step 6: Save JSON Files
    save_metadata(video_id, metadata)
    save_transcript(video_id, cleaned_transcript)

    # Step 7: Return Response
    return {
        
    "status": "success",
    "video_id": video_id,
    "title": metadata["title"],
    "channel": metadata["author"],
    "duration": metadata["length"],
    "total_chunks": len(cleaned_transcript["segments"]),
    "message": "Video processed successfully"
}
    