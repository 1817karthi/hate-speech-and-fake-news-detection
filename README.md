# Graph-Augmented Hate Speech & Fake News Detection

This project implements a **graph-augmented natural language understanding (NLU)** system for:

- Hate Speech Detection (binary)
- Fake News Detection (binary)

It combines a **transformer language model** (RoBERTa / DeBERTa) with a **heterogeneous graph** and a **Graph Attention Network (GAT)**, trained in a **multi-task** fashion.

## Project Structure

- `backend/` – model training, graph pipeline, and FastAPI backend.
- `frontend/` – React web application for inference and visualization.
- `data/` – raw and processed datasets (not committed).
- `configs/` – YAML/JSON configuration files.
- `scripts/` – helper scripts (data prep, training, serving).
- `docs/` – documentation and architecture diagrams.

## Step-by-Step Guide to Run the Website

### Prerequisites

- Python 3.10 or higher
- Node.js 18+ and npm
- GPU recommended (CUDA-capable) for training, but CPU works for inference

### Step 1: Open PowerShell and Navigate to Project

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection"
```

### Step 2: Create Python Virtual Environment (Recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

You should see `(.venv)` in your prompt.

### Step 3: Install Backend Dependencies

```powershell
cd backend
pip install -r requirements.txt
cd ..
```

**Note:** This may take several minutes. If you encounter errors:
- For `torch-geometric`: You may need to install PyTorch first separately
- For `spacy`: After installing, run `python -m spacy download en_core_web_sm`

### Step 4: Prepare Data (First Time Only)

Place your dataset files in `data/raw/` according to the structure expected by `configs/datasets.yaml`, then run:

```powershell
python .\scripts\prepare_datasets.py
python .\scripts\make_splits.py
```

**Note:** If you don't have datasets yet, the API will still start but predictions will use a dummy/placeholder model.

### Step 5: Build Graph (First Time Only)

```powershell
python .\scripts\build_graph.py
```

This creates the heterogeneous graph structure used by the GAT model.

### Step 6: Train Model (First Time Only)

```powershell
python .\scripts\train_multitask.py
```

**Note:** Training can take hours/days depending on your GPU. For quick testing, you can skip this step and the API will use a placeholder model.

### Step 7: Export Model for Inference (First Time Only)

```powershell
python .\scripts\export_model.py
```

This packages the trained model for the FastAPI backend.

### Step 8: Start the Backend API Server

**Open a PowerShell window** and run:

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection"
.\.venv\Scripts\activate  # if using venv
cd backend
python .\uvicorn_run.py
```

You should see output like:
```
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Keep this window open!** The API is now running at `http://localhost:8000`.

### Step 9: Start the Frontend (React App)

**Open a NEW PowerShell window** (keep the backend running) and run:

```powershell
cd "C:\Users\admin\OneDrive\Documents\major project hate speech detection\frontend"
npm install
npm run dev
```

You should see output like:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

### Step 10: Open the Website

Open your web browser and go to:
```
http://localhost:5173
```

You should see the **Hate Speech & Fake News Detection** interface where you can:
- Enter text in the text area
- Click "Analyze Text"
- View predictions for both hate speech and fake news
- See confidence scores and explanations

### Stopping the Servers

- **Backend:** Press `Ctrl+C` in the backend PowerShell window
- **Frontend:** Press `Ctrl+C` in the frontend PowerShell window

## Troubleshooting

### Backend won't start
- Check that port 8000 is not in use: `netstat -ano | findstr :8000`
- Ensure all dependencies are installed: `pip install -r backend/requirements.txt`
- Check `backend/app/config.py` for model path issues

### Frontend won't start
- Ensure Node.js is installed: `node --version`
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and reinstall: `rm -r node_modules` then `npm install`

### Model not found errors
- Run `python .\scripts\export_model.py` to create the model artifacts
- Check that `backend/models/` contains the exported model files

### CORS errors in browser
- Ensure the backend is running on port 8000
- Check `frontend/src/api/client.js` has the correct API URL

## Development

For detailed architecture and development notes, see `docs/architecture.md`.
