from app.services.retrieval_service import retrieve_context
from app.services.indexing_service import build_video_index
from app.models.question_request import QuestionRequest
from app.models.question_response import QuestionResponse

from llm.gemini_service import generate_answer
from app.utils.prompt_builder import build_prompt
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
    total_chunks = build_video_index(video_id)

    # Step 7: Return Response
    return {
        
    "status": "success",
    "video_id": video_id,
    "title": metadata["title"],
    "channel": metadata["author"],
    "duration": metadata["length"],
    "total_chunks": total_chunks,
    "message": "Video processed successfully"
}
@app.post("/ask", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):

    # Retrieve relevant context from FAISS
    context = retrieve_context(
        request.video_id,
        request.question
    )

    # Build prompt
    prompt = build_prompt(
        context,
        request.question
    )

    # Generate answer using Gemini
    answer = f"""
================ RETRIEVED CONTEXT ================

{context}

================ USER QUESTION ================

{request.question}

==================================================

Gemini API is temporarily disabled because the API quota has been exhausted.
"""

    return QuestionResponse(
        question=request.question,
        answer=answer
    )
    