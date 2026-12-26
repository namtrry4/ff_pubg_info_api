<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🔵 Game UID Checker API · Hacker Theme</title>
  <style>
    /* ===== RESET ===== */
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: 'Fira Code', 'Courier New', Courier, monospace;
    }

    /* ===== FULL PAGE HACKER BACKGROUND ===== */
    body {
      background-color: #05080a;
      background-image:
        linear-gradient(45deg, rgba(0, 255, 255, 0.04) 25%, transparent 25%),
        linear-gradient(-45deg, rgba(0, 255, 255, 0.04) 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, rgba(0, 255, 255, 0.04) 75%),
        linear-gradient(-45deg, transparent 75%, rgba(0, 255, 255, 0.04) 75%);
      background-size: 40px 40px;
      min-height: 100vh;
      padding: 2rem 1rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      color: #b0ffff;
    }

    /* ===== HACKER FRAME ===== */
    .hacker-frame {
      width: 100%;
      max-width: 1100px;
      background: #0b0f12;
      border: 2px solid #00ffff;
      border-radius: 16px;
      padding: 1.5rem;
      box-shadow:
        0 0 10px #00ffff,
        0 0 25px rgba(0, 255, 255, 0.45),
        inset 0 0 25px rgba(0, 255, 255, 0.15);
      animation: borderPulse 3s infinite alternate;
    }

    @keyframes borderPulse {
      0% {
        box-shadow: 0 0 8px #00ffff, 0 0 18px rgba(0, 255, 255, 0.4),
          inset 0 0 12px rgba(0, 255, 255, 0.15);
      }
      100% {
        box-shadow: 0 0 18px #00ffff, 0 0 38px rgba(0, 255, 255, 0.75),
          inset 0 0 24px rgba(0, 255, 255, 0.35);
      }
    }

    /* ===== HEADER / FOOTER ===== */
    .hacker-header,
    .hacker-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.5rem;
      padding: 0.6rem 1rem;
      background: #070b0e;
      border: 1px solid #00ffff80;
      border-radius: 8px;
      font-size: 0.85rem;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: #00ffff;
      text-shadow: 0 0 6px #00ffff, 0 0 12px #00ffff80;
      box-shadow: 0 0 14px #00ffff40;
    }

    .hacker-footer {
      margin-top: 1.5rem;
      justify-content: center;
      text-align: center;
    }

    .dot {
      display: inline-block;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #00ffff;
      box-shadow: 0 0 12px #00ffff, 0 0 24px #00ffff;
      margin-right: 6px;
      animation: blink 1.4s infinite;
    }

    @keyframes blink {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.3; }
    }

    /* ===== NEON CONTENT ===== */
    .neon-content {
      margin-top: 1.5rem;
      background: rgba(0, 20, 30, 0.72);
      border: 1px solid #00ffff80;
      border-radius: 12px;
      padding: 1.5rem;
      color: #c8ffff;
      text-shadow: 0 0 4px #00ffff, 0 0 8px #00ffff80;
      box-shadow: inset 0 0 30px #00ffff20, 0 0 18px #00ffff40;
      line-height: 1.6;
      overflow-x: auto;
    }

    .neon-content h1,
    .neon-content h2,
    .neon-content h3 {
      color: #ffffff;
      text-shadow: 0 0 12px #00ffff, 0 0 28px #00ffff80;
      margin: 1.4em 0 0.6em;
      letter-spacing: 1px;
      font-weight: 500;
    }

    .neon-content h1 {
      font-size: 1.9rem;
      border-bottom: 1px solid #00ffff80;
      padding-bottom: 0.3rem;
    }
    .neon-content h2 { font-size: 1.45rem; }
    .neon-content h3 { font-size: 1.2rem; }

    .neon-content p { margin: 0.7em 0; }

    .neon-content pre {
      background: rgba(0, 30, 40, 0.8);
      padding: 1rem;
      border-radius: 8px;
      border-left: 4px solid #00ffff;
      margin: 1rem 0;
      overflow-x: auto;
      color: #d0ffff;
      text-shadow: 0 0 5px #00ffff;
      font-size: 0.9rem;
    }

    .neon-content code {
      font-family: 'Fira Code', 'Courier New', monospace;
      color: #d0ffff;
      text-shadow: 0 0 5px #00ffff;
    }

    .neon-content pre code {
      white-space: pre;
    }

    .neon-content a {
      color: #00ffff;
      text-decoration: none;
      border-bottom: 1px dotted #00ffff;
    }

    .neon-content a:hover {
      text-shadow: 0 0 12px #00ffff, 0 0 24px #00ffff;
    }

    .neon-content ul,
    .neon-content ol {
      padding-left: 1.6rem;
      margin: 0.8rem 0;
    }

    .neon-content li { margin: 0.3rem 0; }

    .neon-content table {
      border-collapse: collapse;
      width: 100%;
      margin: 1.2rem 0;
      border: 1px solid #00ffff60;
    }

    .neon-content th,
    .neon-content td {
      border: 1px solid #00ffff60;
      padding: 0.55rem 0.9rem;
      text-align: left;
    }

    .neon-content th {
      background: #00ffff15;
      color: #ffffff;
      font-weight: 500;
    }

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar { width: 8px; background: #070b0e; }
    ::-webkit-scrollbar-thumb {
      background: #00ffff;
      border-radius: 4px;
      box-shadow: 0 0 10px #00ffff;
    }

    @media (max-width: 700px) {
      .hacker-frame { padding: 1rem; }
      .neon-content { padding: 1rem; font-size: 0.88rem; }
      .hacker-header, .hacker-footer { font-size: 0.7rem; }
    }
  </style>
</head>
<body>

  <div class="hacker-frame">

    <!-- HEADER -->
    <div class="hacker-header">
      <span><span class="dot"></span> root@game-uid-api ~ #</span>
      <span>⚡ HACKER STYLE ⚡</span>
    </div>

    <!-- NEON CONTENT -->
    <div class="neon-content">

      <h1>🔵 Game UID Checker API</h1>
      <p><strong>Yes! We'll use your preferred structure with <code>check.py</code> in the root directory.</strong></p>

      <h2>1. Project structure</h2>
<pre><code>game-uid-api/
│
├── check.py
│
├── requirements.txt
│
└── vercel.json</code></pre>

      <h2>2. <code>check.py</code></h2>
<pre><code>import re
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
        r'&lt;meta[^&gt;]+name=["\']csrf-token["\'][^&gt;]+content=["\']([^"\']+)',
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
        "name": data.get("name")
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
            "name": data.get("name")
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
            "pubg": "/api/check?game=pubg&amp;uid=51914163697",
            "freefire": "/api/check?game=freefire&amp;uid=18994388997"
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

    if not uid.isdigit() or not (5 &lt;= len(uid) &lt;= 20):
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
        )</code></pre>

      <h2>3. <code>requirements.txt</code></h2>
<pre><code>fastapi
requests</code></pre>

      <h2>4. <code>vercel.json</code></h2>
<pre><code>{
  "version": 2,
  "builds": [
    {
      "src": "check.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "check.py"
    }
  ]
}</code></pre>

      <h2>5. Deploy</h2>
      <ul>
        <li>Upload all three files to GitHub.</li>
        <li>Open <a href="https://vercel.com/new" target="_blank" rel="noopener">Vercel New Project</a>.</li>
        <li>Import your GitHub repository.</li>
        <li>Select <strong>Other</strong> as the framework preset.</li>
        <li>Click Deploy.</li>
      </ul>

      <h2>6. Live API URLs</h2>
      <p>Replace <code>YOUR-DOMAIN</code> with your Vercel domain.</p>
      <table>
        <thead>
          <tr><th>Game</th><th>API</th></tr>
        </thead>
        <tbody>
          <tr><td>PUBG</td><td><code>/api/check?game=pubg&amp;uid=51914163697</code></td></tr>
          <tr><td>Free Fire</td><td><code>/api/check?game=freefire&amp;uid=18994388997</code></td></tr>
          <tr><td>Documentation</td><td><code>/docs</code></td></tr>
        </tbody>
      </table>

      <p><strong>Important:</strong> This setup uses FastAPI's <code>app</code> object in <code>check.py</code> as the Vercel Python entry point. The upstream services may impose restrictions or change their APIs.</p>

    </div>

    <!-- FOOTER -->
    <div class="hacker-footer">
      <span><span class="dot"></span> SYSTEM READY</span>
      <span>🔒 NEON BLUE OVERLAY</span>
      <span><span class="dot"></span> HACK THE PLANET</span>
    </div>

  </div>

</body>
</html>
