---
name: gemini-browser-bridge
description: "Automate interaction with the Google Gemini web application in a Chromium or Antigravity browser via Chrome DevTools Protocol (CDP). Verifies Google account login status, attaches documents and code files using native CDP file input assignment, enters prompts into the Angular Quill rich editor, triggers Angular dirty checking, streams real-time responses, and extracts complete outputs directly into the running agent context."
license: Apache-2.0
risk: unknown
source: local
metadata:
  version: "1.0.0"
  target: "Google Gemini Web (gemini.google.com)"
  protocol: "Chrome DevTools Protocol (CDP) WebSocket"
---

# Gemini Browser Bridge Skill

The **Gemini Browser Bridge** enables any coding or reasoning agent to programmatically control, communicate with, and ingest data from a live Google Gemini session running inside an active browser (such as Antigravity or Chromium).

Unlike third-party API wrappers that require separate billing keys and lack web-specific features, this skill directly operates the official Google Gemini web interface (`https://gemini.google.com/app`). It handles Google login verification, file attachments, Angular-specific UI change detection pitfalls, response streaming, and context ingestion into the calling agent.

---

## 1. Architectural Overview & Workflow

```mermaid
flowchart TD
    A["Calling Agent (Python / CLI)"] --> B["Port Auto-Discovery<br>(DevToolsActivePort / Scan)"]
    B --> C["Target Matching<br>(gemini.google.com / /json/new)"]
    C --> D{"Google Login Check"}
    D -- "Logged Out" --> E["Initiate Google Sign-In<br>(accounts.google.com)"]
    D -- "Authenticated" --> F{"Files to Upload?"}
    F -- "Yes" --> G["Mount Hidden File Input<br>DOM.setFileInputFiles via CDP"]
    F -- "No" --> H["Inject Prompt into Quill Editor<br>rich-textarea .ql-editor"]
    G --> H
    H --> I["CDP Key Event Dispatch<br>(Trigger Angular Dirty-Checking)"]
    I --> J["Morph & Click Button<br>button[aria-label='Send message']"]
    J --> K["Stream & Monitor Generation<br>(Detect .stop-button & text stabilization)"]
    K --> L["Extract Response & Capture Screenshot"]
    L --> M["Ingest Structured JSON & Markdown<br>into Agent Context"]
```

---

## 2. Directory Structure & Included Scripts

The skill provides ready-to-run automation scripts located at:
`C:\Users\LOQ\.gemini\config\skills\gemini-browser-bridge\scripts\`

- [`scripts/browser_cdp.py`](file:///C:/Users/LOQ/.gemini/config/skills/gemini-browser-bridge/scripts/browser_cdp.py): Dynamic DevTools debugging port auto-discovery, CDP WebSocket connection management, and DOM evaluation helpers.
- [`scripts/gemini_login.py`](file:///C:/Users/LOQ/.gemini/config/skills/gemini-browser-bridge/scripts/gemini_login.py): Verifies Google Account authentication status and initiates login navigation if unauthenticated.
- [`scripts/gemini_client.py`](file:///C:/Users/LOQ/.gemini/config/skills/gemini-browser-bridge/scripts/gemini_client.py): Full CLI and programmatic interface for document uploads, prompt injection, streaming, screenshot capture, and context extraction.

---

## 3. Quick-Start Commands for Agents

### A. Check Google Login Status
Verifies if the browser session is authenticated and extracts the logged-in user's profile:
```bash
python C:\Users\LOQ\.gemini\config\skills\gemini-browser-bridge\scripts\gemini_login.py
```
*Sample JSON Output:*
```json
{
  "is_logged_in": true,
  "account_name": "KNNivedh Bhat",
  "account_email": "nivedhbhat15@gmail.com",
  "current_url": "https://gemini.google.com/app/...",
  "status_message": "Authenticated as KNNivedh Bhat (nivedhbhat15@gmail.com)"
}
```

If unauthenticated, trigger sign-in navigation:
```bash
python C:\Users\LOQ\.gemini\config\skills\gemini-browser-bridge\scripts\gemini_login.py --login
```

---

### B. Submit a Text Prompt & Ingest Response
Sends a prompt, streams the output until completion, and prints structured JSON to stdout while saving markdown to disk:
```bash
python C:\Users\LOQ\.gemini\config\skills\gemini-browser-bridge\scripts\gemini_client.py \
  --prompt "Analyze Indian penal laws under BNS 2023 vs IPC 1860" \
  --output "C:\Users\LOQ\Downloads\gemini_analysis.md" \
  --screenshot "C:\Users\LOQ\Downloads\gemini_shot.png"
```

---

### C. Upload Documents/Files with a Complex Prompt
Uploads one or more local files (PDFs, text files, code, images) using native CDP file input assignment, submits the prompt, and extracts the generated analysis:
```bash
python C:\Users\LOQ\.gemini\config\skills\gemini-browser-bridge\scripts\gemini_client.py \
  --files "C:\Users\LOQ\Downloads\petition_draft.pdf" "C:\Users\LOQ\Downloads\evidence_chat.txt" \
  --prompt "Review this petition and evidence. Identify statutory gaps under BNSS Section 144." \
  --output "C:\Users\LOQ\Downloads\gemini_review.md"
```

---

## 4. In-Depth Technical Protocols & DOM Architecture

### Protocol 1: Active Port Discovery & Session Binding
Chromium-based environments and Antigravity start with dynamic remote debugging (`--remote-debugging-port=0`). 

To connect reliably without hardcoding port numbers:
1. **Primary Mechanism:** Read the first line of `<user-data-dir>\DevToolsActivePort`.
   - Antigravity: `%APPDATA%\Antigravity\DevToolsActivePort`
   - Chrome: `%LOCALAPPDATA%\Google\Chrome\User Data\DevToolsActivePort`
   - Edge: `%LOCALAPPDATA%\Microsoft\Edge\User Data\DevToolsActivePort`
2. **Fallback Mechanism:** Ping `http://127.0.0.1:<port>/json/version` across common debugging ports (`61844`, `52828`, `9222`).
3. **Tab Matching:** Query `http://127.0.0.1:<port>/json` and look for targets where `url` contains `gemini.google.com` or `title` contains `Gemini`.
4. **Auto-Tab Creation:** If no tab is open, issue `PUT http://127.0.0.1:<port>/json/new?https://gemini.google.com/app`.

---

### Protocol 2: File Upload via Native CDP (No OS Dialogs)
Google Gemini renders its file input lazily. Direct DOM querying initially shows `input[type="file"]` as unmounted or hidden.

**The Golden Upload Pattern:**
1. Click the upload button to mount the file inputs into the DOM:
   ```javascript
   const btn = document.querySelector('button[aria-label*="Upload & tools" i]');
   if (btn) btn.click();
   ```
2. Enable the DOM agent in CDP: `DOM.enable`.
3. Evaluate the file input to get a RemoteObject:
   ```javascript
   document.querySelector('input.hidden-file-input')
   ```
4. Call `DOM.setFileInputFiles` passing the `objectId` of the file input element and the array of absolute local file paths:
   ```python
   await cdp.send_cmd("DOM.setFileInputFiles", {
       "objectId": obj_id,
       "files": ["C:\\path\\to\\document.pdf"]
   })
   ```
5. Dispatch `Escape` key to close the popup tools menu.
6. Poll the DOM for `mat-progress-spinner` or `.upload-progress` until upload finishes and the file chip (`.file-card`, `file-chip`) appears.

---

### Protocol 3: Angular & Quill Change Detection Bypass
In Gemini's Angular frontend, the send button defaults to a microphone icon (`button[aria-label="Dictate"]`).

Setting text via `innerHTML` or `quill.setText(..., 'api')` updates the DOM visual text, **but does NOT trigger Angular's dirty checking**. Consequently, the Send button stays in the `Dictate` state and cannot be clicked.

**The Multi-Step Activation Sequence:**
1. Focus the editor: `document.querySelector('rich-textarea .ql-editor').focus()`.
2. Clear any lingering drafts: `document.execCommand('selectAll')`; `document.execCommand('delete')`.
3. Insert text via Quill API:
   ```javascript
   const rich = document.querySelector('rich-textarea');
   rich.__quill.setText(promptText, 'user');
   ```
4. Collapse selection range to the end of the text.
5. **Critical Dirty-Check Trigger:** Dispatch a native keyboard event via CDP:
   ```python
   await cdp.send_cmd("Input.dispatchKeyEvent", {
       "type": "rawKeyDown",
       "text": " ",
       "key": " "
   })
   await cdp.send_cmd("Input.dispatchKeyEvent", {
       "type": "keyUp",
       "key": " "
   })
   ```
6. Angular immediately detects user activity, destroys `button[aria-label="Dictate"]`, and mounts `button[aria-label="Send message"]` with CSS class `ng-star-inserted`.
7. Click the Send button:
   ```javascript
   document.querySelector('button[aria-label="Send message"]').click();
   ```

---

### Protocol 4: Streaming Detection & Response Stabilization
Gemini streams answers incrementally. Relying on fixed sleep timers either truncates long legal analyses or wastes minutes waiting.

**The Completion Algorithm:**
1. Wait 3 seconds post-click for generation to initialize.
2. Poll every 2 seconds for generation state:
   ```javascript
   const isGenerating = !!document.querySelector(
       '.stop-button, button[aria-label*="Stop response" i], mat-icon[fonticon="stop"]'
   );
   const responses = Array.from(document.querySelectorAll(
       'message-content, .model-response-text, [data-test-id="model-response"]'
   ));
   const lastResponse = responses[responses.length - 1];
   return {
       isGenerating: isGenerating,
       text: lastResponse ? lastResponse.innerText : ""
   };
   ```
3. When `isGenerating == False` and `len(text) > 0`, start a stabilization counter:
   - If `len(text) == prev_len` across 2 consecutive checks (4-6 seconds), the response is complete.
   - Break the loop and return `text`.

---

### Protocol 5: Ingesting Extracted Output into Current Agent Context
When an agent invokes `gemini_client.py` from Python or shell, it receives a clean JSON envelope on stdout:

```json
{
  "status": "SUCCESS",
  "prompt_length": 154,
  "response_length": 4820,
  "response_text": "### Statutory Analysis\n\nUnder Section 144 of the BNSS, 2023...",
  "attached_files": ["c:\\Users\\LOQ\\Downloads\\petition.pdf"],
  "account": "KNNivedh Bhat (nivedhbhat15@gmail.com)",
  "output_path": "c:\\Users\\LOQ\\Downloads\\gemini_analysis.md",
  "screenshot_path": "c:\\Users\\LOQ\\Downloads\\gemini_shot.png"
}
```

#### How the Agent Ingests the Data:
1. **Direct Memory Ingestion:** Parse stdout via `json.loads(output)["response_text"]` and inject directly into the agent's prompt reasoning or scratchpad.
2. **Artifact Ingestion:** When `--output` points to `<appDataDir>\brain\<conversation-id>\<filename>.md`, the response is automatically preserved as a project artifact.
3. **Subagent Delegation:** Any subagent can run the CLI command to consult Gemini for a second opinion, audit a diff, or generate cross-examination questions, and immediately pass the parsed JSON back to the parent agent.

---

## 5. Programmatic Python API

For direct integration inside Python modules:

```python
import asyncio
from browser_cdp import discover_devtools_port, find_or_create_gemini_target
from gemini_client import interact_with_gemini

async def consult_gemini():
    result = await interact_with_gemini(
        prompt="Analyze Section 531 of the BNSS savings clause.",
        file_paths=["C:/docs/fir_copy.pdf"],
        output_path="C:/docs/gemini_audit.md",
        screenshot_path="C:/docs/gemini_shot.png",
        timeout=180
    )
    
    if result["status"] == "SUCCESS":
        print(f"Received {result['response_length']} characters from {result['account']}")
        gemini_response = result["response_text"]
        # Use gemini_response in your current agent workflow
        return gemini_response
    else:
        print(f"Error: {result.get('message')}")

# Run
asyncio.run(consult_gemini())
```

---

## 6. Defensive Troubleshooting & Edge Cases

| Issue / Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| `ConnectionRefusedError: [WinError 1225]` | DevTools port changed after browser restart. | Use `discover_devtools_port()` which automatically checks `%APPDATA%\Antigravity\DevToolsActivePort`. |
| Button remains "Dictate" instead of "Send message" | Angular change detection not triggered by programmatic text insertion. | Dispatch a native space keystroke via `cdp.dispatch_key(" ", " ")` after inserting text into Quill. |
| File input node ID is 0 or not found | File inputs are rendered lazily upon opening the menu. | Trigger `button[aria-label*="Upload & tools" i].click()` first, then query `input.hidden-file-input`. |
| Message truncation on long prompts (>10k chars) | Chromium `execCommand('insertText')` chokes on massive strings. | The skill automatically routes large texts through Quill's native API: `rich.__quill.setText(prompt, 'user')`. |
| File upload dialog blocks script execution | OS native file picker modal was opened. | Never click the secondary "Files" menu item directly. Always pass files directly to `DOM.setFileInputFiles` with the `objectId`. |
