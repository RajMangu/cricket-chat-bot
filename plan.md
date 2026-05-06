# Cricket AI — Implementation Plan

## Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python 3.11+) |
| AI Model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| Frontend | Vanilla JS — `code.html` used as-is, no redesign |
| Markdown Rendering | `marked.js` via CDN (injected into `code.html`) |
| Config | `python-dotenv` — `GEMINI_API_KEY` loaded from `.env` |
| Server | Uvicorn, port 8000 |

---

## Free Tier Limits (gemini-2.5-flash-lite)

- 15 Requests Per Minute (RPM)
- 1,000 Requests Per Day (RPD)
- 1M token context window
- Multimodal (text + image) supported

---

## Project Structure

```
cricket-ai/
├── main.py              # FastAPI app — all routes
├── .env                 # GEMINI_API_KEY=your_key_here (never committed)
├── .env.example         # Template with placeholder key
├── requirements.txt     # Python dependencies
└── code.html            # UI from Google Stitch — served at /
```

---

## Components in Build Order

### 1. Environment & Dependencies
- Create `.env` with `GEMINI_API_KEY`.
- `requirements.txt`:
  ```
  fastapi
  uvicorn[standard]
  google-generativeai
  python-dotenv
  python-multipart
  ```
- Load key in `main.py` using `python-dotenv` before initializing the SDK.

### 2. FastAPI App Skeleton (`main.py`)
- Initialize FastAPI app.
- Mount `code.html` as a static file served at `GET /`.
- Configure CORS if needed for local dev.
- Initialize Gemini client: `genai.configure(api_key=os.getenv("GEMINI_API_KEY"))`.

### 3. System Instruction
- Define a module-level `SYSTEM_INSTRUCTION` string that:
  - Establishes the bot as a cricket expert.
  - Instructs it to be **helpful and direct** for general cricket questions.
  - Allows appropriate disclaimers only where genuinely needed.
  - Instructs refusal only for: off-topic requests, harmful content, abusive asks.
  - Example: *"You are Cricket AI, an expert cricket assistant. Answer all cricket-related questions helpfully and accurately. For general technique and knowledge questions, provide real guidance. Add disclaimers only when advice requires personalized professional assessment. Politely decline only off-topic, harmful, or abusive requests."*

### 4. `/chat` POST Endpoint
- **Input:** JSON body `{ "message": "string" }`
- **Processing:**
  1. Validate `message` is non-empty (400 if blank).
  2. Call `gemini-2.5-flash-lite` with the system instruction and user message.
  3. Return `{ "reply": "<markdown string>" }`.
- **Error handling:**
  - Catch `429` → retry once after `asyncio.sleep(2)` → if still failing, return friendly busy message.
  - Catch `403` / `PermissionDenied` / `GoogleAPIError` → return actual error detail in `{ "reply": "..." }` — do NOT use generic message.
  - Catch all other exceptions → log + return generic retry message.

### 5. `/vision` POST Endpoint
- **Input:** `multipart/form-data` with `file` (image) and optional `prompt` (text).
- **Processing:**
  1. Read image bytes, encode to base64, determine MIME type.
  2. Send to Gemini with a two-part prompt:
     - Part 1: Image bytes.
     - Part 2: Text — first ask Gemini to verify the image is cricket-related, then analyze it.
  3. If Gemini determines image is not cricket-related, return the redirect message.
  4. Otherwise return the analysis as `{ "reply": "<markdown string>" }`.
- **Error handling:** Same 429 / 403 / other pattern as `/chat`.

### 6. Frontend Wiring (`code.html` modifications)
The following are the **only** changes made to `code.html` — the design and layout are untouched:

1. **Add `marked.js` CDN** in `<head>`:
   ```html
   <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
   ```

2. **Remove all demo/placeholder content** — any hardcoded sample messages or fake conversation history in the HTML must be deleted. The chat list starts empty.

3. **Wire the Send button** to `POST /chat` via `fetch`.

4. **Wire the image button** to open a file picker and `POST /vision` via `fetch` with `FormData`.

5. **Empty-send guard** — on every `input` event on the textarea, check `value.trim().length > 0`. Toggle the Send button's `disabled` attribute and pointer-events class accordingly.

6. **Chip click handlers** — clicking a suggested prompt chip populates the textarea with that question and immediately submits it (same as pressing Send).

7. **Render bot replies with `marked.parse(reply)`** — inject the result as `innerHTML` in the bot bubble, never as `textContent`.

8. **Auto-scroll** — after each message is appended, scroll the chat container to the bottom.

9. **Hide empty state** — once the first message is sent, hide the empty-state `<div>` (icon + heading + chips) and show the chat message list instead.

10. **Loading indicator** — show a pulsing "thinking" bubble while awaiting the API response; remove it when the reply arrives.

---

## API Reference
- Gemini SDK docs: https://ai.google.dev/gemini-api/docs
- `gemini-2.5-flash-lite` model string: `gemini-2.5-flash-lite-preview-06-17` *(verify latest string at ai.google.dev)*
