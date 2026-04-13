import json
from pathlib import Path

import pandas as pd

from backend.src.data.loader import load_unified_dataset, unified_records_to_dataframe
from backend.src.data.cleaning import basic_clean_dataframe, deduplicate_by_text
from backend.src.data.balancing import simple_upsample_minority


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    config_path = project_root / "configs" / "datasets.yaml"
    output_dir = project_root / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    records = load_unified_dataset(config_path)
    df = unified_records_to_dataframe(records)

    # Basic cleaning and deduplication
    df = basic_clean_dataframe(df)
    df = deduplicate_by_text(df, text_column="text")

    # Optional simple balancing per-task
    if "hate_label" in df.columns:
        df_hate = df[df["hate_label"].notna()].copy()
        df_hate = simple_upsample_minority(df_hate, label_column="hate_label")
        df = pd.concat([df[df["hate_label"].isna()], df_hate], ignore_index=True)

    if "fake_label" in df.columns:
        df_fake = df[df["fake_label"].notna()].copy()
        df_fake = simple_upsample_minority(df_fake, label_column="fake_label")
        df = pd.concat([df[df["fake_label"].isna()], df_fake], ignore_index=True)

    output_path = output_dir / "unified_dataset.parquet"
    df.to_parquet(output_path, index=False)
    print(f"Saved unified dataset to {output_path}")


if __name__ == "__main__":
    main()


