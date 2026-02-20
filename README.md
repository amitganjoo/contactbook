# Contact Book – Web App

A Flask-based contact manager with a beautiful dark UI.

## Files
- `app.py` – Flask backend + SQLite REST API
- `templates/index.html` – Frontend UI
- `requirements.txt` – Python dependencies
- `Procfile` – For Render / Railway deployment

---

## 🚀 Deploy for FREE in 5 minutes

### Option 1 – Render.com (easiest, recommended)

1. Create a free account at https://render.com
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub (push this folder to a GitHub repo first)
   - Or use "Public Git Repo" and paste your GitHub URL
4. Settings:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Click **Deploy** — you'll get a live URL like `https://contact-book-xxxx.onrender.com`

> ⚠️ Free tier spins down after inactivity (first request takes ~30s to wake up)

---

### Option 2 – Railway.app

1. Sign up at https://railway.app (free $5 credit/month)
2. **New Project** → **Deploy from GitHub repo**
3. It auto-detects the Procfile — click Deploy
4. Go to **Settings → Domains** → Generate Domain
5. You'll get a live URL immediately

---

### Option 3 – Run locally

```bash
pip install -r requirements.txt
python app.py
# Open http://localhost:5000
```

---

## Features
- ✅ Add contacts (name, address, phone)
- ✅ Live search
- ✅ Edit contacts (inline modal)
- ✅ Delete contacts
- ✅ SQLite persistent storage
- ✅ REST API (`/api/contacts`)
