from pathlib import Path
import json

import pandas as pd

from backend.src.data.splits import make_stratified_train_val_test, make_stratified_kfolds


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "processed" / "unified_dataset.parquet"
    if not data_path.exists():
        raise FileNotFoundError(f"Unified dataset not found at {data_path}. Run prepare_datasets.py first.")

    df = pd.read_parquet(data_path)

    splits_dir = project_root / "data" / "splits"
    splits_dir.mkdir(parents=True, exist_ok=True)

    # Train/val/test split
    tvt = make_stratified_train_val_test(df)
    (splits_dir / "train_ids.jsonl").write_text("\n".join(tvt.train_ids), encoding="utf-8")
    (splits_dir / "val_ids.jsonl").write_text("\n".join(tvt.val_ids), encoding="utf-8")
    (splits_dir / "test_ids.jsonl").write_text("\n".join(tvt.test_ids), encoding="utf-8")

    # K-fold splits
    folds = make_stratified_kfolds(df)
    folds_path = splits_dir / "kfolds.json"
    folds_serializable = [
        {"train_ids": train_ids, "val_ids": val_ids} for train_ids, val_ids in folds
    ]
    folds_path.write_text(json.dumps(folds_serializable, indent=2), encoding="utf-8")

    print(f"Saved splits to {splits_dir}")


if __name__ == "__main__":
    main()


