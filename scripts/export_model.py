from pathlib import Path

import torch

from backend.src.inference.pipeline import InferencePipeline


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    pipeline = InferencePipeline(project_root)
    models_dir = project_root / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "gat": pipeline.gat.state_dict(),
            "head": pipeline.head.state_dict(),
        },
        models_dir / "multitask_inference.pt",
    )
    print(f"Exported model to {models_dir}")


if __name__ == "__main__":
    main()


