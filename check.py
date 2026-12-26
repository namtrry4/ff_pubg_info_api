
import re
import requests
from urllib.parse import unquote
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Game UID Checker API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

TIMEOUT = 20

USER_AGENT = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 Chrome/140.0.0.0 Mobile Safari/537.36"


def pubg_check(uid):
    base = "https://gamerhubstore.shop"
    page_url = base + "/tools/pubg-mobile-id-checker"

    session = requests.Session()

    headers = {
        "User-Agent": USER_AGENT,
        "Accept-Language": "en-US,en;q=0.9"
    }

    page = session.get(page_url, headers=headers, timeout=TIMEOUT)
    page.raise_for_status()

    match = re.search(
        r'<meta[^>]+name=["\']csrf-token["\'][^>]+content=["\']([^"\']+)',
        page.text,
        re.I
    )

    csrf = match.group(1) if match else None

    if not csrf:
        token = session.cookies.get("XSRF-TOKEN")
        if token:
            csrf = unquote(token)

    if not csrf:
        raise ValueError("CSRF token not found")

    api_headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Origin": base,
        "Referer": page_url,
        "X-Requested-With": "XMLHttpRequest",
        "X-CSRF-TOKEN": csrf,
        "User-Agent": USER_AGENT
    }

    response = session.post(
        page_url + "/check",
        headers=api_headers,
        json={"input1": uid},
        timeout=TIMEOUT
    )

    response.raise_for_status()
    data = response.json()

    return {
        "game": "PUBG Mobile",
        "uid": uid,
        "valid": data.get("valid"),
        "name": data.get("name"),
        "dev" : "@PoisonXT"
    }


def freefire_check(uid):
    url = "https://rosgayshop.com/ff-check.php"

    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://rosgayshop.com/direct-topup/details/free-fire-diamond-top-up"
    }

    response = requests.get(
        url,
        params={"uid": uid},
        headers=headers,
        timeout=TIMEOUT
    )

    response.raise_for_status()
    data = response.json()

    if data.get("success") and not data.get("error"):
        return {
            "game": "Free Fire",
            "uid": data.get("uid", uid),
            "valid": True,
            "name": data.get("name"),
            "DEV" : "@PoisonXT"
        }

    return {
        "game": "Free Fire",
        "uid": uid,
        "valid": False,
        "name": None,
        "message": data.get("message", "Invalid UID")
    }


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Game UID Checker API is running",
        "games": ["PUBG Mobile", "Free Fire"],
        "endpoints": {
            "pubg": "/api/check?game=pubg&uid=51914163697",
            "freefire": "/api/check?game=freefire&uid=18994388997"
        },
        "docs": "/docs"
    }


@app.get("/api/check")
def check(
    game: str = Query(...),
    uid: str = Query(...)
):
    game = game.strip().lower()
    uid = uid.strip()

    if game not in ["pubg", "freefire"]:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": "Game must be pubg or freefire"
            }
        )

    if not uid.isdigit() or not (5 <= len(uid) <= 20):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": "Invalid UID"
            }
        )

    try:
        result = (
            pubg_check(uid)
            if game == "pubg"
            else freefire_check(uid)
        )

        return {
            "success": True,
            "result": result
        }

    except requests.Timeout:
        return JSONResponse(
            status_code=504,
            content={
                "success": False,
                "error": "Provider timeout"
            }
        )

    except requests.RequestException:
        return JSONResponse(
            status_code=502,
            content={
                "success": False,
                "error": "Provider connection failed"
            }
        )

    except ValueError as e:
        return JSONResponse(
            status_code=502,
            content={
                "success": False,
                "error": str(e)
            }
        )

    except Exception:
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "Internal server error"
            }
        )
