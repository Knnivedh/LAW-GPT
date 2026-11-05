"""
gemini_login.py - Google Account Authentication & Session Verification for Gemini Web.

Detects current session, verifies logged-in user profile, and assists
in initiating login when unauthenticated.
"""

import sys
import json
import asyncio
from typing import Dict, Any, Optional
from browser_cdp import discover_devtools_port, find_or_create_gemini_target, CDPClient


async def check_login_status(ws_url: str) -> Dict[str, Any]:
    """
    Checks if Google Gemini is currently authenticated.
    
    Returns:
        Dict with keys:
            is_logged_in (bool)
            account_name (str)
            account_email (str)
            current_url (str)
            status_message (str)
    """
    async with CDPClient(ws_url) as cdp:
        check_expr = r"""(() => {
            const url = window.location.href;
            
            // Check for Google Account button in top right
            const accountBtn = document.querySelector('button[aria-label*="Google Account" i], a[aria-label*="Google Account" i], img.gb_m, .gb_d');
            const accountAria = accountBtn ? (accountBtn.getAttribute('aria-label') || '') : '';
            
            // Check for Sign in button
            const signInBtn = document.querySelector('a[href*="accounts.google.com"], button[aria-label*="Sign in" i], a[aria-label*="Sign in" i], .sign-in-button');
            
            // Parse email from aria-label if present e.g. "Google Account: Name (email@domain.com)"
            let email = "";
            let name = "";
            if (accountAria) {
                const match = accountAria.match(/Google Account:\s*(.*?)\s*\((.*?)\)/i);
                if (match) {
                    name = match[1].trim();
                    email = match[2].trim();
                } else {
                    name = accountAria.trim();
                }
            }
            
            // Check editor presence as secondary proof of active app session
            const hasEditor = !!document.querySelector('rich-textarea, .ql-editor');
            
            return {
                url: url,
                hasAccountBtn: !!accountBtn,
                accountAria: accountAria,
                accountName: name,
                accountEmail: email,
                hasSignInBtn: !!signInBtn,
                hasEditor: hasEditor
            };
        })()"""
        
        data = await cdp.eval_js(check_expr)
        
        is_logged_in = bool(data.get("accountEmail") or (data.get("hasAccountBtn") and data.get("hasEditor")))
        
        if is_logged_in:
            return {
                "is_logged_in": True,
                "account_name": data.get("accountName") or "Authenticated User",
                "account_email": data.get("accountEmail") or "Unknown Email",
                "current_url": data.get("url"),
                "status_message": f"Authenticated as {data.get('accountName')} ({data.get('accountEmail')})"
            }
        elif data.get("hasSignInBtn") or "accounts.google.com" in data.get("url", ""):
            return {
                "is_logged_in": False,
                "account_name": "",
                "account_email": "",
                "current_url": data.get("url"),
                "status_message": "User is logged out. Google Sign-In prompt detected."
            }
        else:
            return {
                "is_logged_in": False,
                "account_name": "",
                "account_email": "",
                "current_url": data.get("url"),
                "status_message": "Gemini page loaded, but neither active account avatar nor sign-in button confirmed."
            }


async def initiate_login(ws_url: str) -> Dict[str, Any]:
    """
    Clicks the Sign In button or navigates to the Google Accounts login page.
    """
    async with CDPClient(ws_url) as cdp:
        click_expr = """(() => {
            const signInBtn = document.querySelector('a[href*="accounts.google.com"], button[aria-label*="Sign in" i], a[aria-label*="Sign in" i], .sign-in-button');
            if (signInBtn) {
                signInBtn.click();
                return 'CLICKED_SIGN_IN';
            }
            window.location.href = 'https://accounts.google.com/ServiceLogin?service=mail&continue=https://gemini.google.com/app';
            return 'NAVIGATED_TO_LOGIN';
        })()"""
        action = await cdp.eval_js(click_expr)
        return {
            "action_taken": action,
            "instruction": "Please complete Google Authentication in the opened browser window. Once logged in, re-run status check."
        }


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Google Gemini Authentication Checker")
    parser.add_argument("--port", type=int, default=None, help="Custom DevTools debugging port")
    parser.add_argument("--login", action="store_true", help="Initiate Google sign-in navigation if logged out")
    args = parser.parse_args()

    try:
        port, method = discover_devtools_port(args.port)
        target = find_or_create_gemini_target(port)
        ws_url = target.get("webSocketDebuggerUrl")
        if not ws_url:
            print(json.dumps({"error": "No webSocketDebuggerUrl found on target"}))
            sys.exit(1)

        status = asyncio.run(check_login_status(ws_url))
        if not status["is_logged_in"] and args.login:
            login_res = asyncio.run(initiate_login(ws_url))
            status["login_initiated"] = login_res

        print(json.dumps(status, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
