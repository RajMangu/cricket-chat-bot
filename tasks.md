# Cricket AI — Build Tasks

## Ordered Task List

**Task 1 — Project scaffold**
Create the project folder `cricket-ai/`. Add `requirements.txt` with: `fastapi`, `uvicorn[standard]`, `google-generativeai`, `python-dotenv`, `python-multipart`. Copy `code.html` into the folder.

**Task 2 — Environment setup**
Create `.env` with `GEMINI_API_KEY=your_key_here` and `.env.example` as a committed template. Add `.env` to `.gitignore` so the key is never committed.

**Task 3 — FastAPI skeleton + static file serving**
Create `main.py`. Load `GEMINI_API_KEY` from `.env` using `python-dotenv`. Configure the Gemini client with `genai.configure(api_key=...)`. Add a `GET /` route that serves `code.html` as an HTML response. Confirm the page loads at `http://localhost:8000`.

**Task 4 — System instruction**
Define a module-level `SYSTEM_INSTRUCTION` constant in `main.py`. It must instruct the model to be a helpful cricket expert, answer general cricket questions directly, add disclaimers only when genuinely needed, and refuse only off-topic, harmful, or abusive requests. The bot must NOT refuse routine cricket knowledge or technique questions.

**Task 5 — `/chat` POST endpoint**
Implement `POST /chat` accepting JSON `{ "message": "string" }`. Validate the message is non-empty (return HTTP 400 if blank). Call `gemini-2.5-flash-lite` with the system instruction and user message. Return `{ "reply": "<markdown string>" }` on success.

**Task 6 — Error handling in `/chat` (429, 403, other)**
Wrap the Gemini call in try/except. For HTTP 429 (rate limit): retry exactly once after `asyncio.sleep(2)`; if it fails again, return `{ "reply": "Cricket AI is a bit busy right now — try again in a moment." }`. For HTTP 403, `PermissionDenied`, or any `GoogleAPIError`: return `{ "reply": f"API error: {str(e)}" }` with the real error text — do NOT use the generic busy message. For all other exceptions: log the traceback and return `{ "reply": "Something went wrong — please retry." }`.

**Task 7 — `/vision` POST endpoint**
Implement `POST /vision` accepting `multipart/form-data` with a `file` field (image) and optional `prompt` text. Read the image bytes, detect MIME type, and send to Gemini as a multimodal prompt that first asks whether the image is cricket-related. If not, return the polite redirect message. If yes, return the cricket analysis. Apply the same 429/403/other error handling as Task 6.

**Task 8 — Remove all demo data from `code.html`**
Inspect `code.html` for any hardcoded sample messages, fake conversation bubbles, placeholder bot replies, or demo conversation history. Delete all of it. The `<main>` chat area must be empty (showing only the empty-state block) when the page first loads.

**Task 9 — Add `marked.js` and wire Send to `/chat`**
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` in `code.html`'s `<head>`. Write a `sendMessage()` JS function that reads the textarea value, appends a user bubble to the chat, calls `POST /chat`, and renders the response using `marked.parse(reply)` as `innerHTML` inside a bot bubble. Never use `textContent` for bot replies — Markdown must render as HTML.

**Task 10 — Empty-send guard**
Attach an `input` event listener to the textarea. On every keystroke, check `textarea.value.trim().length > 0`. If true: remove `disabled`, remove `pointer-events-none`, update button colour to active green. If false: add `disabled`, add `pointer-events-none`, revert button to grey. The Send button must also be disabled on initial page load (it already is in the exported HTML — preserve this).

**Task 11 — Wire image upload button to `/vision`**
Attach a `click` handler to the image icon button that opens a hidden `<input type="file" accept="image/*">`. On file selection, create a `FormData` object, append the file, optionally include any text in the textarea as `prompt`, then `POST /vision`. Render the response the same way as `/chat` — with `marked.parse()`.

**Task 12 — Chip click handlers + empty-state hide logic**
Add `click` handlers to each of the four suggested-prompt chips so clicking one populates the textarea with that question and immediately calls `sendMessage()`. On the first message send (from chip or manual input), hide the empty-state container (`display: none`) and make the chat message list visible.

**Task 13 — Loading indicator + auto-scroll**
Before the `fetch` call in `sendMessage()`, append a "thinking" bubble (e.g., animated dots or a pulsing placeholder) to the chat list and scroll to the bottom. Remove the thinking bubble when the response arrives and replace it with the real bot reply bubble. After every append, call `chatContainer.scrollTop = chatContainer.scrollHeight`.

**Task 14 — Smoke test and final check**
Start the server with `uvicorn main:app --reload --port 8000`. Verify: (a) page loads at `/`, (b) Send is disabled when textarea is empty, (c) a cricket question returns a formatted Markdown reply, (d) an off-topic image returns the redirect message, (e) a chip click submits correctly, (f) setting an invalid API key shows the real error message in chat (not the generic busy message).
