# Quick Start Guide - Run the Website

## Option 1: Automated Script (Easiest)

Simply run:

```powershell
.\run_website.ps1
```

This will:
- Create/activate Python virtual environment
- Check and install dependencies
- Start backend API in a new window
- Start frontend React app in current window

Then open your browser to: **http://localhost:5173**

---

## Option 2: Manual Step-by-Step

### Step 1: Setup Python Environment

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection"
python -m venv .venv
.\.venv\Scripts\activate
```

### Step 2: Install Backend Dependencies

```powershell
cd backend
pip install -r requirements.txt
cd ..
```

**Important:** If you get errors:
- Install PyTorch first: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`
- Download spaCy model: `python -m spacy download en_core_web_sm`

### Step 3: Install Frontend Dependencies

```powershell
cd frontend
npm install
cd ..
```

### Step 4: Start Backend API (Terminal 1)

```powershell
.\.venv\Scripts\activate
cd backend
python .\uvicorn_run.py
```

Wait for: `INFO: Uvicorn running on http://0.0.0.0:8000`

### Step 5: Start Frontend (Terminal 2 - NEW WINDOW)

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection\frontend"
npm run dev
```

Wait for: `Local: http://localhost:5173/`

### Step 6: Open Website

Open browser: **http://localhost:5173**

---

## Troubleshooting

### "Module not found" errors
- Make sure virtual environment is activated: `.\.venv\Scripts\activate`
- Reinstall dependencies: `pip install -r backend/requirements.txt`

### Backend won't start
- Check port 8000 is free: `netstat -ano | findstr :8000`
- If occupied, edit `configs/api.yaml` to change port

### Frontend won't start
- Delete `frontend/node_modules` and run `npm install` again
- Check Node.js version: `node --version` (need 18+)

### "Model not found" warnings
- This is OK for first run - the API will use placeholder predictions
- To train a real model, see `README.md` for training steps

### CORS errors
- Make sure backend is running on port 8000
- Check `frontend/src/api/client.js` has correct API URL

---

## What You'll See

1. **Text Input Form** - Enter text to analyze
2. **Analyze Button** - Click to send to backend
3. **Results** - Shows:
   - Hate Speech: Yes/No with confidence %
   - Fake News: True/Fake with confidence %
   - Important keywords highlighted
   - Graph neighbor information

---

## Stopping the Servers

- **Backend:** Press `Ctrl+C` in backend terminal
- **Frontend:** Press `Ctrl+C` in frontend terminal
- Or close the terminal windows

