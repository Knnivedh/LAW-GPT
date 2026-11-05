"""
browser_cdp.py - Low-level Chrome DevTools Protocol (CDP) WebSocket Engine.

Provides auto-discovery of active debugging ports, target listing,
and clean asynchronous execution of CDP methods and DOM evaluations.
"""

import os
import glob
import json
import urllib.request
import asyncio
import websockets
from typing import Any, Dict, List, Optional, Tuple


def discover_devtools_port(custom_port: Optional[int] = None) -> Tuple[int, str]:
    """
    Auto-discovers the active Chrome/Antigravity DevTools debugging port.
    
    1. Checks explicit custom_port if provided.
    2. Reads DevToolsActivePort from Antigravity/Chrome user data directories.
    3. Scans common default ports (61844, 52828, 9222).
    """
    if custom_port:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{custom_port}/json/version", timeout=1) as resp:
                if resp.status == 200:
                    return custom_port, f"Custom port {custom_port} active"
        except Exception:
            pass

    # Search common DevToolsActivePort files
    search_paths = [
        os.path.expandvars(r"%APPDATA%\Antigravity\DevToolsActivePort"),
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data\DevToolsActivePort"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\User Data\DevToolsActivePort"),
    ]

    for p in search_paths:
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    lines = f.read().splitlines()
                    if lines and lines[0].strip().isdigit():
                        port = int(lines[0].strip())
                        with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=1) as resp:
                            if resp.status == 200:
                                return port, f"Discovered via {p}"
            except Exception:
                continue

    # Fallback to scanning common ports
    for port in [61844, 52828, 9222, 9223]:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=0.5) as resp:
                if resp.status == 200:
                    return port, f"Found via active scan on port {port}"
        except Exception:
            continue

    raise ConnectionError("Could not detect any active Chrome/Antigravity remote debugging port. Ensure browser is running with remote debugging enabled.")


def list_targets(port: int) -> List[Dict[str, Any]]:
    """Fetches list of all inspectable tabs/targets from the debugging port."""
    url = f"http://127.0.0.1:{port}/json"
    with urllib.request.urlopen(url, timeout=3) as resp:
        return json.loads(resp.read().decode("utf-8"))


def find_or_create_gemini_target(port: int) -> Dict[str, Any]:
    """
    Finds an existing Google Gemini tab, or opens a new tab navigating to Gemini.
    """
    targets = list_targets(port)
    for t in targets:
        url = t.get("url", "")
        title = t.get("title", "")
        if "gemini.google.com" in url or "Gemini" in title:
            return t

    # If not found, create a new target
    create_url = f"http://127.0.0.1:{port}/json/new?https://gemini.google.com/app"
    req = urllib.request.Request(create_url, method="PUT")
    with urllib.request.urlopen(req, timeout=5) as resp:
        new_target = json.loads(resp.read().decode("utf-8"))
        return new_target


class CDPClient:
    """Async WebSocket client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str):
        self.ws_url = ws_url
        self.ws: Optional[websockets.WebSocketClientProtocol] = None
        self._msg_id = 0

    async def __aenter__(self):
        self.ws = await websockets.connect(self.ws_url, max_size=50 * 1024 * 1024)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.ws:
            await self.ws.close()

    async def send_cmd(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Sends a CDP command and awaits its matching result."""
        self._msg_id += 1
        cid = self._msg_id
        payload = {"id": cid, "method": method}
        if params is not None:
            payload["params"] = params

        await self.ws.send(json.dumps(payload))

        while True:
            raw = await self.ws.recv()
            msg = json.loads(raw)
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP Error ({method}): {msg['error']}")
                return msg.get("result", {})

    async def eval_js(self, expression: str, return_by_value: bool = True) -> Any:
        """Evaluates JavaScript expression in the page context."""
        res = await self.send_cmd("Runtime.evaluate", {
            "expression": expression,
            "returnByValue": return_by_value,
            "awaitPromise": True
        })
        val_obj = res.get("result", {})
        if return_by_value:
            return val_obj.get("value")
        return val_obj

    async def dispatch_key(self, text: str = " ", key: str = " "):
        """Dispatches an actual key down + up event to trigger Angular dirty-checking."""
        await self.send_cmd("Input.dispatchKeyEvent", {
            "type": "rawKeyDown",
            "text": text,
            "key": key,
            "unmodifiedText": text
        })
        await self.send_cmd("Input.dispatchKeyEvent", {
            "type": "keyUp",
            "key": key
        })
