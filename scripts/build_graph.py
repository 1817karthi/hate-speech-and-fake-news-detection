from pathlib import Path

from backend.src.graph.build_graph import build_graph


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    config_path = project_root / "configs" / "graph.yaml"
    g = build_graph(config_path)
    print(g)


if __name__ == "__main__":
    main()


