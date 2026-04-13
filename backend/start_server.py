#!/usr/bin/env python3
"""
Simple server startup script that ensures everything works.
Run this from the project root: python backend/start_server.py
"""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# Now import and run
import uvicorn
import yaml

def main():
    api_cfg_path = project_root / "configs" / "api.yaml"
    if api_cfg_path.exists():
        with api_cfg_path.open("r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
    else:
        cfg = {}
    
    host = cfg.get("host", "0.0.0.0")
    port = cfg.get("port", 8000)
    
    print("=" * 50)
    print("Starting Backend API Server")
    print("=" * 50)
    print(f"Project root: {project_root}")
    print(f"Server: http://{host}:{port}")
    print(f"Health check: http://localhost:{port}/health")
    print("=" * 50)
    print()
    
    try:
        uvicorn.run(
            "backend.app.main:app",
            host=host,
            port=port,
            reload=False,  # Disable reload for stability
        )
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"\nError starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

