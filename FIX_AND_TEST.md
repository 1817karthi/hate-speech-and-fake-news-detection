# Complete Fix Guide - Step by Step

## Problem: Website Not Working

I've identified and fixed several issues. Follow these steps:

---

## Step 1: Stop Everything

1. Close **Backend API Server** window
2. Close **Frontend React App** window
3. Close any browser tabs with the website

---

## Step 2: Test Backend Manually

Open PowerShell and run:

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection"
.\.venv\Scripts\activate
python backend\start_server.py
```

**What to look for:**

✅ **GOOD:** You see:
```
==================================================
Starting Backend API Server
==================================================
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

❌ **BAD:** You see errors like:
- "ModuleNotFoundError" → Go to Step 3
- "FileNotFoundError" → Go to Step 4
- "Port already in use" → Change port in `configs/api.yaml`

**Keep this window open if it works!**

---

## Step 3: Fix Missing Dependencies

If you see "ModuleNotFoundError":

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection"
.\.venv\Scripts\activate
cd backend
pip install -r requirements.txt
cd ..
```

Then try Step 2 again.

---

## Step 4: Create Missing Files (If Needed)

The backend should work even without model files (it uses fallback predictions).

But if you want to test with real predictions later:

```powershell
# Create data directories
mkdir data\processed -Force
mkdir data\graph -Force
mkdir data\splits -Force
mkdir models -Force
```

---

## Step 5: Test Backend in Browser

With backend running (from Step 2), open browser:

```
http://localhost:8000/health
```

**Expected:** `{"status":"ok"}`

If this works, backend is OK! ✅

---

## Step 6: Test Prediction Endpoint

In browser, open Developer Tools (F12), go to Console tab, and run:

```javascript
fetch('http://localhost:8000/predict', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({texts: ['test message']})
})
.then(r => r.json())
.then(console.log)
.catch(console.error)
```

**Expected:** You see a JSON response with predictions.

---

## Step 7: Start Frontend

Open a **NEW PowerShell window**:

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection\frontend"
npm run dev
```

Wait for: `Local: http://localhost:5173/`

---

## Step 8: Test Website

1. Open browser: http://localhost:5173
2. Press F12 (Developer Tools)
3. Go to Console tab
4. Enter some text and click "Analyze Text"
5. Watch the console for errors

**If you see errors, check:**

### Error: "Failed to fetch"
- Backend not running → Go back to Step 2
- Wrong URL → Check `frontend/src/api/client.js`

### Error: "CORS policy"
- Backend CORS not enabled → Check `backend/app/main.py` has CORSMiddleware

### Error: "404 Not Found"
- Wrong endpoint → Check backend routes in `backend/app/main.py`

---

## Step 9: Use the Fixed Startup Script

Once everything works manually, you can use the automated script:

1. Close both servers
2. Run `Open Website.bat`
3. It should work now!

---

## Common Issues & Quick Fixes

### Issue: "Cannot find module 'backend'"
**Fix:** Make sure you're running from project root, not from backend folder

### Issue: Backend crashes immediately
**Check:** Look at the error message in the backend window
- Missing file → Create it or ignore (fallback will work)
- Import error → Run `pip install -r backend/requirements.txt`

### Issue: Frontend can't connect
**Check:**
1. Backend is running (Step 2)
2. Backend responds to http://localhost:8000/health
3. No firewall blocking port 8000

### Issue: Predictions always return 0.0
**This is OK!** It means fallback mode is working. To get real predictions:
1. Prepare data: `python scripts/prepare_datasets.py`
2. Build graph: `python scripts/build_graph.py`
3. Train model: `python scripts/train_multitask.py`
4. Restart backend

---

## Success Checklist

✅ Backend starts without errors  
✅ http://localhost:8000/health returns `{"status":"ok"}`  
✅ Frontend starts without errors  
✅ http://localhost:5173 loads  
✅ Submitting text shows predictions (even if dummy values)  
✅ No errors in browser console (F12)

---

## Still Not Working?

1. **Copy the exact error message** from:
   - Backend window
   - Browser console (F12)
   - Frontend window

2. **Check these files exist:**
   - `backend/app/main.py`
   - `backend/start_server.py`
   - `frontend/src/api/client.js`
   - `configs/api.yaml`

3. **Try the simplest test:**
   ```powershell
   python backend/start_server.py
   ```
   Then open: http://localhost:8000/health

If this doesn't work, the issue is with Python/backend setup, not the website code.

