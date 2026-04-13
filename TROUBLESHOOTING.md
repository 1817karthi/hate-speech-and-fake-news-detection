# Troubleshooting: Backend Not Sending Predictions

## Quick Fix Checklist

### ✅ Step 1: Check Backend is Running

Look at the **Backend API Server** window. You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
✓ Inference pipeline loaded successfully
```

If you see errors, read them carefully.

---

### ✅ Step 2: Test Backend Directly

Open your browser and go to:
```
http://localhost:8000/health
```

You should see: `{"status":"ok"}`

If this doesn't work, the backend isn't running properly.

---

### ✅ Step 3: Check Browser Console

1. Open the website in your browser (http://localhost:5173)
2. Press `F12` to open Developer Tools
3. Click the **Console** tab
4. Try submitting a prediction
5. Look for any red error messages

Common errors:
- **"Failed to fetch"** = Backend not running or CORS issue
- **"Network error"** = Backend URL wrong or backend crashed
- **"404 Not Found"** = Wrong API endpoint

---

### ✅ Step 4: Check Backend Console for Errors

Look at the **Backend API Server** window. Common issues:

#### Issue: "Graph artifacts not found"
**Fix:**
```powershell
python scripts/build_graph.py
```

#### Issue: "Module not found"
**Fix:**
```powershell
.\.venv\Scripts\activate
cd backend
pip install -r requirements.txt
```

#### Issue: "CUDA out of memory" or GPU errors
**Fix:** The code should fall back to CPU automatically. If not, edit `backend/app/main.py` and change:
```python
self.device = torch.device("cpu")  # Force CPU
```

---

### ✅ Step 5: Verify CORS is Working

The backend should have CORS enabled. Check `backend/app/main.py` has:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", ...],
    ...
)
```

If you modified the frontend port, add it to the `allow_origins` list.

---

### ✅ Step 6: Test API Directly

Open PowerShell and run:
```powershell
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{\"texts\": [\"test message\"]}'
```

Or use a tool like Postman to test the `/predict` endpoint.

---

## Common Solutions

### Solution 1: Restart Everything

1. Close both backend and frontend windows
2. Run `Open Website.bat` again
3. Wait 15 seconds
4. Try again

### Solution 2: Reinstall Dependencies

```powershell
.\.venv\Scripts\activate
cd backend
pip install -r requirements.txt --force-reinstall
cd ..\frontend
npm install
```

### Solution 3: Check Ports

Make sure ports 8000 and 5173 are not used by other programs:
```powershell
netstat -ano | findstr :8000
netstat -ano | findstr :5173
```

### Solution 4: Use Fallback Mode

If the model files are missing, the backend should still work with dummy predictions. Check the backend console - it should say:
```
⚠ Warning: Could not load model pipeline
⚠ Using fallback predictions (dummy model)
```

If you see this, predictions will still work but with placeholder values.

---

## Still Not Working?

1. **Copy the exact error message** from:
   - Browser Console (F12)
   - Backend window
   - Frontend window

2. **Check these files exist:**
   - `backend/app/main.py`
   - `frontend/src/api/client.js`
   - `configs/api.yaml`

3. **Verify the API URL** in `frontend/src/api/client.js` is:
   ```javascript
   const API_BASE_URL = "http://localhost:8000";
   ```

---

## Expected Behavior

When working correctly:
1. Backend shows: `✓ Inference pipeline loaded successfully`
2. Frontend loads without console errors
3. Submitting text shows predictions (even if dummy values)
4. No CORS errors in browser console

