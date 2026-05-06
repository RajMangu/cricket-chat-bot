# Cricket AI — Product Requirements Document

## Vision

Cricket AI is a domain-specialized conversational assistant that gives cricket fans, players, and enthusiasts instant, accurate, and engaging answers about every aspect of the sport — from rules and player stats to match analysis and technique tips. It is helpful first, cautious only when necessary.

---

## Target User

- **Primary:** Cricket fans aged 16–40 who want quick, trustworthy information without wading through search results.
- **Secondary:** Amateur players and coaches looking for technique advice and match insights.
- **Tertiary:** Students and newcomers learning the game's rules and history.

---

## Must-Have Features

### 1. Topic-Specialized Chat
- The bot answers cricket-domain questions: rules, formats, players, stats, tournaments, techniques, match analysis, historical records, and equipment.
- The bot must be **helpful, not paranoid.** General informational questions — including well-established cricket practices, common technique guidance, and widely known facts — must be answered directly, with appropriate disclaimers only when genuinely needed (e.g., "consult a certified coach for personalized training plans").
- The bot **refuses only**: seriously harmful instructions, off-topic asks (politics, medicine, etc.), and requests that are abusive or clearly out-of-scope.
- Routine questions like "how do I improve my batting stance?" or "what's the best grip for an off-spin delivery?" must receive real, useful answers — not refusals.

### 2. Image Upload with Topic Verification
- Users can upload an image (cricket match scenes, player photos, pitch conditions, batting shots, equipment, scoreboards).
- The `/vision` endpoint sends the image to Gemini multimodal and checks if the image is cricket-related before responding.
- If the image is **not cricket-related**, the bot returns a polite redirect: *"This image doesn't appear to be related to Cricket. Try uploading a match scene, player, bat, or field setup."*
- If the image **is cricket-related**, the bot describes and analyzes it (shot type, fielding position, pitch condition, player identification attempt, etc.).

### 3. Suggested Prompts (Empty State)
- On first load, four tappable example questions are shown: "How does LBW work?", "IPL points table?", "Kohli vs Babar?", "Tips for spin bowling?"
- Clicking a chip populates the input and submits it automatically.

### 4. Empty-Send Guard
- The Send button is visually disabled (greyed out, `pointer-events: none`) when the textarea is empty or contains only whitespace.
- It becomes active as soon as the user types a non-whitespace character.

### 5. Markdown Rendering
- Gemini natively outputs Markdown (bold, italics, bullet lists, headers). All bot responses must render as formatted HTML — raw `**` and `*` symbols must never appear in the chat UI.

### 6. Error Handling (User-Visible)
- **HTTP 429 (Rate Limit):** Retry once after a 2-second backoff. On continued failure, show: *"Cricket AI is a bit busy right now — try again in a moment."*
- **HTTP 403 / PermissionDenied / GoogleAPIError:** Show the actual error message in the chat (e.g., *"API key is invalid or has no permissions for this project"*). Do not swallow this as a generic busy message — distinguishing it is critical for debugging.
- **Other exceptions:** Log server-side and show: *"Something went wrong — please retry."*

---

## Non-Goals

- No user authentication or accounts in v1.
- No persistent chat history across sessions.
- No live score data integration (responses are knowledge-based, not real-time).
- No mobile app — web only.
- No multi-language support in v1.

---

## Success Criteria

| Metric | Target |
|---|---|
| Empty-send blocked | 100% of empty/whitespace submits prevented |
| Markdown renders correctly | No raw `**` or `*` visible in chat output |
| Image upload works | Accepts JPEG/PNG, routes to `/vision` |
| Off-topic images rejected | Polite redirect shown, no hallucinated cricket response |
| 429 retry logic | One automatic retry before showing busy message |
| 403 errors visible | Actual API error shown in chat, not generic message |
| Page loads under 2s | On a standard mobile connection |
