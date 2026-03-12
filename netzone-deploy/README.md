# 🚀 Gokul's NetZone — Deployment Guide

## Option 1: Railway (FREE — Easiest, 2 minutes)

1. Go to https://railway.app and sign up (free)
2. Click **"New Project"** → **"Deploy from GitHub"**
3. Upload this folder to a GitHub repo (or use Railway CLI below)
4. Railway auto-detects Python and deploys!
5. Your site will be live at: `https://gokuls-netzone.up.railway.app`

### Using Railway CLI (even faster):
```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

---

## Option 2: Render (FREE tier)

1. Go to https://render.com and sign up
2. Click **"New Web Service"**
3. Connect your GitHub repo (upload this folder first)
4. Settings auto-filled from `render.yaml`
5. Click **Deploy** — live in ~2 minutes

---

## Option 3: Run locally right now

```bash
pip install flask gunicorn
python app.py
# Open: http://localhost:5000
# Admin: http://localhost:5000/admin
```

---

## Option 4: VPS / DigitalOcean

```bash
git clone <your-repo>
cd netzone-deploy
pip install -r requirements.txt
gunicorn app:app --bind 0.0.0.0:80 --workers 2 --daemon
```

---

## Pages

| URL | Description |
|-----|-------------|
| `/` | Main customer website |
| `/admin` | Gokul's admin dashboard |

## APIs

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/stats` | GET | Live seat counts |
| `/api/seats` | GET | All 50 seats |
| `/api/seats/:id` | POST | Toggle seat status |
| `/api/book` | POST | Submit booking |
| `/api/bookings` | GET | View all bookings |
| `/api/ticker` | GET | Dynamic ticker messages |
