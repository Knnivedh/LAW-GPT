"""
gemini_client.py - Full-Featured Automated Client for Google Gemini Web.

Handles document attachments, prompt insertion with Angular dirty-check triggering,
real-time streaming monitoring, response extraction, and agent context ingestion.
"""

import os
import sys
import json
import time
import base64
import asyncio
import argparse
from typing import Dict, Any, List, Optional
from browser_cdp import discover_devtools_port, find_or_create_gemini_target, CDPClient
from gemini_login import check_login_status


async def attach_files_via_cdp(cdp: CDPClient, file_paths: List[str]) -> bool:
    """
    Attaches local files to Gemini using CDP native DOM.setFileInputFiles.
    Does not trigger any operating system file picker dialogs.
    """
    valid_paths = [os.path.abspath(p) for p in file_paths if os.path.exists(p)]
    if not valid_paths:
        return False

    # 1. Ensure file inputs are mounted (triggering the Upload & tools menu)
    mount_expr = """(() => {
        let inp = document.querySelector('input.hidden-file-input');
        if (!inp) {
            const btn = document.querySelector('button[aria-label*="Upload & tools" i]');
            if (btn) btn.click();
        }
        return !!document.querySelector('input.hidden-file-input');
    })()"""
    await cdp.eval_js(mount_expr)
    await asyncio.sleep(0.5)

    # 2. Enable DOM agent
    await cdp.send_cmd("DOM.enable")

    # 3. Retrieve RemoteObject for the file input
    eval_res = await cdp.send_cmd("Runtime.evaluate", {
        "expression": "document.querySelector('input.hidden-file-input')",
        "returnByValue": False
    })
    obj_id = eval_res.get("result", {}).get("objectId")
    if not obj_id:
        return False

    # 4. Set file input files directly via CDP
    await cdp.send_cmd("DOM.setFileInputFiles", {
        "objectId": obj_id,
        "files": valid_paths
    })

    # Close popup menu if open
    await cdp.dispatch_key("Escape", "Escape")

    # 5. Wait for upload spinner to complete
    for _ in range(30):
        await asyncio.sleep(1)
        spinner_check = """(() => {
            const hasSpinner = !!document.querySelector('mat-spinner, mat-progress-spinner, .upload-progress');
            return hasSpinner;
        })()"""
        is_uploading = await cdp.eval_js(spinner_check)
        if not is_uploading:
            break

    return True


async def insert_prompt_and_activate_send(cdp: CDPClient, prompt_text: str) -> bool:
    """
    Inserts prompt text into the Quill editor and fires a native user keystroke
    to trigger Angular change detection, morphing 'Dictate' into 'Send message'.
    """
    escaped_prompt = json.dumps(prompt_text)

    # Insert text into Quill
    insert_expr = f"""(() => {{
        const rich = document.querySelector('rich-textarea');
        const ql = document.querySelector('rich-textarea .ql-editor');
        if (!ql) return false;
        
        ql.focus();
        document.execCommand('selectAll', false, null);
        document.execCommand('delete', false, null);
        
        if (rich && rich.__quill) {{
            rich.__quill.setText({escaped_prompt}, 'user');
        }} else {{
            document.execCommand('insertText', false, {escaped_prompt});
        }}
        
        // Put cursor at the end
        const range = document.createRange();
        const sel = window.getSelection();
        range.selectNodeContents(ql);
        range.collapse(false);
        sel.removeAllRanges();
        sel.addRange(range);
        return true;
    }})()"""
    inserted = await cdp.eval_js(insert_expr)
    if not inserted:
        return False

    await asyncio.sleep(0.3)

    # Dispatch native space key to force Angular to update button state
    await cdp.dispatch_key(" ", " ")
    await asyncio.sleep(0.3)

    # Check that send button appeared
    btn_check = """(() => {
        const btn = document.querySelector('button[aria-label="Send message"]') ||
                    document.querySelector('button.send-button');
        return !!btn;
    })()"""
    has_send = await cdp.eval_js(btn_check)
    return has_send


async def click_send(cdp: CDPClient) -> bool:
    """Clicks the activated Send button."""
    send_expr = """(() => {
        const btn = document.querySelector('button[aria-label="Send message"]') ||
                    document.querySelector('button.send-button');
        if (btn) {
            btn.click();
            return true;
        }
        return false;
    })()"""
    return bool(await cdp.eval_js(send_expr))


async def wait_for_response(cdp: CDPClient, max_wait_seconds: int = 180) -> str:
    """
    Streams response until completion. Detects generation state by monitoring
    the Stop button and checking length stabilization.
    """
    prev_len = 0
    stable_ticks = 0
    final_text = ""

    # Initial grace period for generation to begin
    await asyncio.sleep(3)

    poll_interval = 2
    max_ticks = max_wait_seconds // poll_interval

    for tick in range(max_ticks):
        await asyncio.sleep(poll_interval)

        poll_expr = """(() => {
            const resps = Array.from(document.querySelectorAll('message-content, .model-response-text, [data-test-id="model-response"], model-response'));
            const lastResp = resps.length > 0 ? resps[resps.length - 1] : null;
            const isGenerating = !!document.querySelector('.stop-button, button[aria-label*="Stop" i], mat-icon[fonticon="stop"], [aria-label*="Stop response" i]');
            
            return {
                count: resps.length,
                text: lastResp ? lastResp.innerText : "",
                isGenerating: isGenerating
            };
        })()"""
        data = await cdp.eval_js(poll_expr)
        if not data:
            continue

        cur_text = data.get("text", "")
        cur_len = len(cur_text)
        is_gen = data.get("isGenerating", False)

        # Log progress periodically
        if tick % 5 == 0 or cur_len != prev_len:
            sys.stderr.write(f"[{tick*poll_interval}s] Response length: {cur_len} chars | isGenerating: {is_gen}\n")
            sys.stderr.flush()

        if cur_len > 0 and not is_gen:
            if cur_len == prev_len:
                stable_ticks += 1
                if stable_ticks >= 2:
                    final_text = cur_text
                    break
            else:
                stable_ticks = 0

        prev_len = cur_len

    if not final_text and prev_len > 0:
        final_text = cur_text

    return final_text


async def capture_screenshot_b64(cdp: CDPClient) -> str:
    """Captures a PNG screenshot of the browser viewport."""
    res = await cdp.send_cmd("Page.captureScreenshot", {"format": "png"})
    return res.get("data", "")


async def interact_with_gemini(
    prompt: str,
    file_paths: Optional[List[str]] = None,
    output_path: Optional[str] = None,
    screenshot_path: Optional[str] = None,
    custom_port: Optional[int] = None,
    timeout: int = 180,
) -> Dict[str, Any]:
    """
    Full automated cycle:
    1. Port auto-discovery & target connection.
    2. Authentication verification.
    3. File attachments (if provided).
    4. Prompt injection & send triggering.
    5. Response streaming & completion detection.
    6. Context ingestion & file export.
    """
    port, discovery_note = discover_devtools_port(custom_port)
    target = find_or_create_gemini_target(port)
    ws_url = target.get("webSocketDebuggerUrl")
    if not ws_url:
        raise RuntimeError("No WebSocket debugger URL available for Gemini tab.")

    # Check authentication
    auth_status = await check_login_status(ws_url)
    if not auth_status["is_logged_in"]:
        return {
            "status": "ERROR_NOT_AUTHENTICATED",
            "message": auth_status["status_message"],
            "instruction": "Run gemini_login.py --login or log in manually in the browser."
        }

    async with CDPClient(ws_url) as cdp:
        # Step 1: Upload attachments if specified
        attached_files = []
        if file_paths:
            ok = await attach_files_via_cdp(cdp, file_paths)
            if ok:
                attached_files = file_paths

        # Step 2: Insert prompt
        ok_prompt = await insert_prompt_and_activate_send(cdp, prompt)
        if not ok_prompt:
            raise RuntimeError("Failed to insert prompt or activate send button.")

        # Step 3: Click send
        ok_send = await click_send(cdp)
        if not ok_send:
            raise RuntimeError("Failed to click Send message button.")

        # Step 4: Stream response until finished
        response_text = await wait_for_response(cdp, max_wait_seconds=timeout)

        # Step 5: Save screenshot if requested
        if screenshot_path:
            b64_data = await capture_screenshot_b64(cdp)
            if b64_data:
                os.makedirs(os.path.dirname(os.path.abspath(screenshot_path)), exist_ok=True)
                with open(screenshot_path, "wb") as f:
                    f.write(base64.b64decode(b64_data))

        # Step 6: Save response text if requested
        if output_path:
            os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(response_text)

        return {
            "status": "SUCCESS",
            "prompt_length": len(prompt),
            "response_length": len(response_text),
            "response_text": response_text,
            "attached_files": attached_files,
            "account": f"{auth_status['account_name']} ({auth_status['account_email']})",
            "output_path": output_path,
            "screenshot_path": screenshot_path,
        }


def main():
    parser = argparse.ArgumentParser(description="Google Gemini Automated Web Browser Assistant")
    parser.add_argument("--prompt", type=str, required=True, help="Prompt text to submit")
    parser.add_argument("--files", nargs="*", default=None, help="Paths to files/documents to upload")
    parser.add_argument("--output", type=str, default=None, help="File path to save response text/markdown")
    parser.add_argument("--screenshot", type=str, default=None, help="File path to save browser screenshot")
    parser.add_argument("--port", type=int, default=None, help="Specific DevTools debugging port")
    parser.add_argument("--timeout", type=int, default=180, help="Max wait seconds for response generation")
    args = parser.parse_args()

    try:
        res = asyncio.run(interact_with_gemini(
            prompt=args.prompt,
            file_paths=args.files,
            output_path=args.output,
            screenshot_path=args.screenshot,
            custom_port=args.port,
            timeout=args.timeout
        ))
        print(json.dumps(res, indent=2))
    except Exception as e:
        print(json.dumps({"status": "ERROR", "error": str(e)}, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
