# Quick Check: Is Your Backend Running?

## Step 1: Check Backend Window

Look at the **Backend API Server** window. You should see:

```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**If you don't see this, the backend is NOT running!**

---

## Step 2: Test Backend in Browser

Open your browser and go to:

```
http://localhost:8000/health
```

**Expected result:** You should see:
```json
{"status":"ok"}
```

**If you see:**
- "This site can't be reached" = Backend is NOT running
- "ERR_CONNECTION_REFUSED" = Backend is NOT running
- Blank page = Backend might be starting, wait 10 seconds

---

## Step 3: Test Prediction Endpoint

Open the file `test_backend_connection.html` in your browser (double-click it).

Click the buttons to test both endpoints.

---

## Step 4: Check Browser Console

1. Open your website: http://localhost:5173
2. Press **F12** to open Developer Tools
3. Click the **Console** tab
4. Try submitting a prediction
5. Look for errors

**Common errors:**

### "Failed to fetch"
- Backend is not running
- Backend crashed
- Wrong URL

### "CORS policy"
- CORS middleware not loaded
- Wrong origin in CORS config

### "404 Not Found"
- Wrong endpoint URL
- Backend route not registered

---

## Quick Fixes

### Backend Not Starting?

1. Check for errors in the Backend window
2. Make sure you're in the right directory:
   ```powershell
   cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection\backend"
   ```
3. Activate virtual environment:
   ```powershell
   .\.venv\Scripts\activate
   ```
4. Run manually:
   ```powershell
   python uvicorn_run.py
   ```

### Backend Starts But Crashes?

Look at the error message in the Backend window. Common issues:

- **"Module not found"** → Run `pip install -r requirements.txt`
- **"Graph artifacts not found"** → Run `python scripts/build_graph.py` (or ignore if using fallback)
- **"Port already in use"** → Change port in `configs/api.yaml`

### Still Not Working?

1. **Restart everything:**
   - Close both windows
   - Run `Open Website.bat` again
   - Wait 15 seconds
   - Try again

2. **Check ports are free:**
   ```powershell
   netstat -ano | findstr :8000
   netstat -ano | findstr :5173
   ```

3. **Test backend directly:**
   ```powershell
   curl http://localhost:8000/health
   ```

---

## Expected Behavior When Working

✅ Backend window shows: `Uvicorn running on http://0.0.0.0:8000`  
✅ Browser can access: http://localhost:8000/health  
✅ Frontend can submit predictions  
✅ No errors in browser console (F12)  
✅ Predictions appear (even if dummy values)

