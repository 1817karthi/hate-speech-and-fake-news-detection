# Fix: "uvicorn module is not found"

## Quick Fix (2 minutes)

**Just double-click:** `INSTALL_QUICK.bat`

This will install the essential packages (FastAPI + Uvicorn) so the website can run.

---

## What Happened?

The error means Python packages aren't installed yet. This is normal for a fresh setup.

---

## Solution Options

### Option 1: Quick Install (Recommended for Testing)

1. **Double-click:** `INSTALL_QUICK.bat`
2. Wait 2-3 minutes for installation
3. Then run: `QUICK_FIX.bat` to test

**This installs:**
- FastAPI (web framework)
- Uvicorn (web server)
- Pydantic (data validation)
- PyYAML (config files)

**Note:** This is enough to run the website, but predictions will be dummy values.

---

### Option 2: Full Install (For Real Predictions)

1. **Double-click:** `INSTALL_DEPENDENCIES.bat`
2. Wait 10-15 minutes (downloads PyTorch, transformers, etc.)
3. Then run: `QUICK_FIX.bat` to test

**This installs everything:**
- All packages from `backend/requirements.txt`
- PyTorch, transformers, graph libraries
- Everything needed for real model predictions

---

## Manual Installation (If Scripts Don't Work)

Open PowerShell in the project folder and run:

```powershell
# 1. Create virtual environment (if not exists)
python -m venv .venv

# 2. Activate it
.\.venv\Scripts\activate

# 3. Install essential packages
pip install fastapi uvicorn[standard] pydantic pyyaml python-multipart
```

Or for full installation:

```powershell
.\.venv\Scripts\activate
cd backend
pip install -r requirements.txt
```

---

## After Installation

1. Run `QUICK_FIX.bat` to test backend
2. If backend starts, run `Open Website.bat` for full website
3. Open browser: http://localhost:5173

---

## Troubleshooting

### "pip is not recognized"
- Python is not installed or not in PATH
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation

### "Permission denied"
- Run PowerShell as Administrator
- Or use: `pip install --user fastapi uvicorn`

### Installation is very slow
- This is normal for PyTorch (large download)
- Use `INSTALL_QUICK.bat` for faster setup (essential packages only)

### Still getting "uvicorn not found" after installation
1. Make sure virtual environment is activated (you should see `(.venv)` in prompt)
2. Verify installation: `pip list | findstr uvicorn`
3. If not found, run: `pip install uvicorn[standard]`

---

## Success Checklist

After installation, you should be able to:

✅ Run: `python -c "import uvicorn; print('OK')"` (no errors)  
✅ Run: `QUICK_FIX.bat` (backend starts)  
✅ Open: http://localhost:8000/health (shows `{"status":"ok"}`)

---

## Next Steps

Once uvicorn is installed:

1. **Test backend:** `QUICK_FIX.bat`
2. **Start website:** `Open Website.bat`
3. **Use website:** http://localhost:5173

