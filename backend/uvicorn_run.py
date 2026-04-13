import uvicorn
from pathlib import Path
import sys
import yaml


def main() -> None:
    # Add project root to Python path
    project_root = Path(__file__).resolve().parents[1]
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    
    api_cfg_path = project_root / "configs" / "api.yaml"
    if api_cfg_path.exists():
        with api_cfg_path.open("r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
    else:
        cfg = {}
    
    print(f"Starting server on {cfg.get('host', '0.0.0.0')}:{cfg.get('port', 8000)}")
    print(f"Project root: {project_root}")
    
    uvicorn.run(
        "backend.app.main:app",
        host=cfg.get("host", "0.0.0.0"),
        port=cfg.get("port", 8000),
        reload=cfg.get("reload", True),
    )


if __name__ == "__main__":
    main()


