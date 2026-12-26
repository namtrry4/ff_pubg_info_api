<div align="center">❄️ GREEN FROST • GAME UID API

🌧️ PUBG MOBILE + FREE FIRE PLAYER LOOKUP

⚡ NEON GREEN • WINTER RAIN • FROST EDITION ⚡


A simple, fast and lightweight game UID information API.

" FEATURES " (#-features) • " INSTALLATION " (#-installation) • " DEPLOYMENT " (#-vercel-deployment) • " API USAGE " (#-api-endpoints)

<div align="center">

❄️ **GREEN FROST • GAME UID API**  
🌧️ **PUBG MOBILE + FREE FIRE PLAYER LOOKUP**  

⚡ **NEON GREEN • WINTER RAIN • FROST EDITION** ⚡

![Python](https://img.shields.io/badge/Python-3.12-39ff14?style=for-the-badge&logo=python&logoColor=39ff14&labelColor=071b12)
![FastAPI](https://img.shields.io/badge/FastAPI-API-39ff14?style=for-the-badge&logo=fastapi&logoColor=39ff14&labelColor=071b12)
![Vercel](https://img.shields.io/badge/Hosted_on-Vercel-39ff14?style=for-the-badge&logo=vercel&logoColor=39ff14&labelColor=071b12)
![License](https://img.shields.io/badge/License-MIT-39ff14?style=for-the-badge&labelColor=071b12)

A simple, fast and lightweight game UID information API.

[FEATURES](#-features) • [INSTALLATION](#-installation) • [DEPLOYMENT](#-vercel-deployment) • [API USAGE](#-api-endpoints)

</div>


---

🌨️ "LET IT RAIN • LET IT GLOW • LET IT GAME" 🌨️

</div>🌿 ABOUT PROJECT

GREEN FROST GAME UID API is a Python-based REST API built with FastAPI.

It allows users and developers to retrieve player information using a PUBG Mobile or Free Fire UID.

🎮 Supported Games

Game| Support| Parameter
PUBG Mobile| ✅ Active integration| "pubg"
Free Fire| ✅ Active integration| "freefire"

❄️ Features

- 🌿 PUBG Mobile player information lookup.
- 💚 Free Fire player information lookup.
- ⚡ Fast JSON responses.
- 🌧️ REST API support.
- 🔥 FastAPI framework.
- ☁️ Vercel deployment support.
- 📱 Android, Python and JavaScript compatible.
- 📖 Interactive Swagger API documentation.
- 🌐 CORS support.

---

📂 PROJECT STRUCTURE

game-uid-api/
│
├── check.py
│
├── requirements.txt
│
└── vercel.json

File| Description
"check.py"| Main Python API application
"requirements.txt"| Required Python packages
"vercel.json"| Vercel deployment configuration

---

⚙️ REQUIREMENTS

Before deploying, make sure you have:

- A GitHub account.
- A Vercel account.
- Python 3.12 (for local testing).
- Git (optional).

📦 Python Dependencies

Your "requirements.txt":

fastapi
requests

---

🚀 INSTALLATION

1. Clone Repository

git clone https://github.com/YOUR-USERNAME/game-uid-api.git

2. Enter Project Folder

cd game-uid-api

3. Install Dependencies

pip install -r requirements.txt

4. Run Locally

uvicorn check:app --reload

5. Open API

http://127.0.0.1:8000

Interactive documentation:

http://127.0.0.1:8000/docs

---

☁️ VERCEL DEPLOYMENT

Host your API for free within Vercel's applicable usage limits.

Step 1 — Upload to GitHub

1. Open https://github.com
2. Create a new repository.
3. Name it "game-uid-api".
4. Upload all three project files.
5. Commit your changes.

Step 2 — Open Vercel

Visit:

https://vercel.com/new

1. Login with GitHub.
2. Click Add New Project.
3. Import your "game-uid-api" repository.
4. Select Framework Preset: "Other".
5. Leave the build and output settings at their defaults.

Step 3 — Deploy

Click:

Deploy

Wait for the deployment to finish.

Step 4 — Get Your API Domain

Example:

https://game-uid-api.vercel.app

Your API is now accessible through this domain.

---

🌐 API ENDPOINTS

🟢 1. PUBG MOBILE UID CHECK

Method: "GET"

Endpoint:

/api/check?game=pubg&uid=51914163697

Full URL:

https://YOUR-DOMAIN.vercel.app/api/check?game=pubg&uid=51914163697

Example Response:

{
  "success": true,
  "result": {
    "game": "PUBG Mobile",
    "uid": "51914163697",
    "valid": true,
    "name": "PlayerName"
  }
}

🟢 2. FREE FIRE UID CHECK

Method: "GET"

Endpoint:

/api/check?game=freefire&uid=18994388997

Full URL:

https://YOUR-DOMAIN.vercel.app/api/check?game=freefire&uid=18994388997

Example Response:

{
  "success": true,
  "result": {
    "game": "Free Fire",
    "uid": "18994388997",
    "valid": true,
    "name": "PlayerName"
  }
}

Player names and validity shown above are illustrative. Actual responses depend on the upstream services.

---

🐍 PYTHON API CALL

Use this code to call your deployed API.

import requests

API_URL = "https://YOUR-DOMAIN.vercel.app/api/check"

game = input("Select game (pubg/freefire): ").strip()
uid = input("Enter Player UID: ").strip()

params = {
    "game": game,
    "uid": uid
}

try:
    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    print("Status:", response.status_code)
    print(response.json())

except requests.RequestException as e:
    print("API Error:", e)

---

🟨 JAVASCRIPT API CALL

async function checkPlayer(game, uid) {

    const API = "https://YOUR-DOMAIN.vercel.app/api/check";

    const params = new URLSearchParams({
        game: game,
        uid: uid
    });

    try {
        const response = await fetch(`${API}?${params}`);

        const data = await response.json();

        console.log(data);

        return data;

    } catch (error) {
        console.error("API Error:", error);
    }
}

// PUBG
checkPlayer("pubg", "51914163697");

// FREE FIRE
checkPlayer("freefire", "18994388997");

---

📱 ANDROID / MOBILE API REQUEST

You can call the API from:

- Android Java.
- Kotlin.
- Sketchware.
- Kodular.
- MIT App Inventor.
- Flutter.
- React Native.

Example request URL:

https://YOUR-DOMAIN.vercel.app/api/check?game=pubg&uid=51914163697

Use an HTTP GET request and parse the returned JSON.

---

📖 API DOCUMENTATION

FastAPI provides automatic interactive documentation.

Documentation| URL
Swagger UI| "/docs"
ReDoc| "/redoc"
API Home| "/"

Example:

https://YOUR-DOMAIN.vercel.app/docs

You can test both games directly through Swagger UI.

---

❌ ERROR RESPONSES

Status| Meaning
"400"| Invalid game or UID
"502"| Upstream provider error
"504"| Provider timeout
"500"| Internal server error
"200"| Request successfully processed

Example invalid game response:

{
  "success": false,
  "error": "Game must be pubg or freefire"
}

---

🌧️ IMPORTANT NOTES

1. This API depends on third-party game lookup services.
2. If an upstream provider changes its API, the integration may stop working.
3. Vercel execution time and usage limits apply.
4. Do not abuse the API or overload upstream services.
5. Add API-key authentication and rate limiting before making the service public.
6. Only use the upstream services in accordance with their terms and permissions.

---

💚 PROJECT DEVELOPER

<div align="center">❄️ GREEN FROST API

WINTER RAIN EDITION

🌿 Built with Python & FastAPI

⚡ Hosted on Vercel

🌧️ Powered by JSON REST API

THANK YOU FOR USING THIS PROJECT!

---

"KEEP CODING • KEEP BUILDING • KEEP GLOWING"

💚 ❄️ 🌧️ 💚

</div>
