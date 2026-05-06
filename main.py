import os
import asyncio
import traceback
from fastapi import FastAPI, Request, File, UploadFile, Form
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core import exceptions

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

app = FastAPI()

SYSTEM_INSTRUCTION = """You are Cricket AI, an expert cricket assistant. 
Answer all cricket-related questions helpfully and accurately. 
For general technique and knowledge questions, provide real guidance. 
Add disclaimers only when advice requires personalized professional assessment. 
Politely decline only off-topic, harmful, or abusive requests."""

class ChatRequest(BaseModel):
    message: str

async def generate_content_with_retry(model, contents):
    try:
        response = await model.generate_content_async(contents)
        return response.text
    except exceptions.ResourceExhausted:
        # HTTP 429
        await asyncio.sleep(2)
        try:
            response = await model.generate_content_async(contents)
            return response.text
        except exceptions.ResourceExhausted:
            return "Cricket AI is a bit busy right now — try again in a moment."
    except (exceptions.PermissionDenied, exceptions.GoogleAPIError) as e:
        return f"API error: {str(e)}"
    except Exception as e:
        traceback.print_exc()
        return "Something went wrong — please retry."

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("code.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    if not request.message or not request.message.strip():
        return JSONResponse(status_code=400, content={"error": "Message cannot be empty."})

    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash-lite",
        system_instruction=SYSTEM_INSTRUCTION
    )

    try:
        reply = await generate_content_with_retry(model, request.message)
        return {"reply": reply}
    except Exception as e:
        traceback.print_exc()
        return {"reply": "Something went wrong — please retry."}


@app.post("/vision")
async def vision_endpoint(file: UploadFile = File(...), prompt: str = Form("")):
    try:
        image_bytes = await file.read()
        mime_type = file.content_type
        
        image_part = {
            "mime_type": mime_type,
            "data": image_bytes
        }
        
        text_prompt = (
            f"First, verify if this image is cricket-related. "
            f"If it is NOT cricket-related, reply EXACTLY with: "
            f"'This image doesn't appear to be related to Cricket. Try uploading a match scene, player, bat, or field setup.' "
            f"If it is cricket-related, analyze it and address the following prompt if provided: {prompt}"
        )
        
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash-lite",
            system_instruction=SYSTEM_INSTRUCTION
        )
        
        reply = await generate_content_with_retry(model, [image_part, text_prompt])
        return {"reply": reply}
    except Exception as e:
        traceback.print_exc()
        return {"reply": "Something went wrong — please retry."}
