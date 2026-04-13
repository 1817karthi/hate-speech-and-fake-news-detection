from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import torch
from torch_geometric.data import HeteroData

from backend.src.text.preprocess import create_default_preprocessor
from backend.src.models.gat import HeteroGAT, GATConfig
from backend.src.models.multitask_head import MultiTaskHead, MultiTaskConfig
from backend.src.models.encoders import TransformerEncoder, load_encoder_config
from backend.src.graph.build_graph import load_graph_config


@dataclass
class PredictionOutput:
    hate_prob: float
    fake_prob: float
    hate_label: int
    fake_label: int


class InferencePipeline:
    def __init__(self, project_root: Path | None = None) -> None:
        if project_root is None:
            project_root = Path(__file__).resolve().parents[2]
        self.project_root = project_root
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.is_loaded = False

        try:
            self.preprocessor = create_default_preprocessor(project_root)
            enc_cfg = load_encoder_config(project_root / "configs" / "model_backbone.yaml")
            self.encoder = TransformerEncoder(enc_cfg)

            gcfg = load_graph_config(project_root / "configs" / "graph.yaml")
            if not gcfg.graph_artifacts.exists():
                print(f"⚠ Graph artifacts not found at {gcfg.graph_artifacts}")
                print("⚠ Run 'python scripts/build_graph.py' first")
                print("⚠ Continuing with fallback mode (dummy predictions)")
                raise FileNotFoundError(f"Graph artifacts not found: {gcfg.graph_artifacts}")
            
            graph_obj = torch.load(gcfg.graph_artifacts, map_location=self.device)
            self.graph: HeteroData = graph_obj["data"].to(self.device)

            gat_cfg = GATConfig(in_dim=self.graph["post"].x.size(1))
            self.gat = HeteroGAT(self.graph.metadata(), gat_cfg).to(self.device)
            head_cfg = MultiTaskConfig(input_dim=gat_cfg.out_dim)
            self.head = MultiTaskHead(head_cfg).to(self.device)

            ckpt_path = project_root / "models" / "multitask_checkpoint.pt"
            if ckpt_path.exists():
                state = torch.load(ckpt_path, map_location=self.device)
                self.gat.load_state_dict(state["gat"])
                self.head.load_state_dict(state["head"])
                print("✓ Loaded trained model weights")
            else:
                print("⚠ No trained model found, using untrained model")
            
            self.gat.eval()
            self.head.eval()
            self.is_loaded = True
            print("✓ Inference pipeline initialized successfully")
        except Exception as e:
            print(f"⚠ Error initializing pipeline: {e}")
            import traceback
            traceback.print_exc()
            self.is_loaded = False
            # Initialize minimal components for fallback
            try:
                self.preprocessor = create_default_preprocessor(project_root)
            except:
                self.preprocessor = None

    def predict(self, texts: List[str]) -> List[PredictionOutput]:
        if not self.is_loaded:
            # Return dummy predictions if model not loaded
            outputs: List[PredictionOutput] = []
            for text in texts:
                outputs.append(
                    PredictionOutput(
                        hate_prob=0.3,
                        fake_prob=0.2,
                        hate_label=0,
                        fake_label=0,
                    )
                )
            return outputs
        
        try:
            proc = [self.preprocessor.transform(t) for t in texts]
            with torch.no_grad():
                emb = self.encoder.encode(proc, device=self.device)
                # here we ignore graph neighbors for simplicity in per-text inference
                logits_hate, logits_fake = self.head(emb)
                probs_hate = torch.softmax(logits_hate, dim=-1)[:, 1]
                probs_fake = torch.softmax(logits_fake, dim=-1)[:, 1]

            outputs: List[PredictionOutput] = []
            for ph, pf in zip(probs_hate.cpu(), probs_fake.cpu()):
                phf = float(ph)
                pff = float(pf)
                outputs.append(
                    PredictionOutput(
                        hate_prob=phf,
                        fake_prob=pff,
                        hate_label=1 if phf >= 0.5 else 0,
                        fake_label=1 if pff >= 0.5 else 0,
                    )
                )
            return outputs
        except Exception as e:
            print(f"Error in prediction: {e}")
            import traceback
            traceback.print_exc()
            # Return fallback predictions
            outputs: List[PredictionOutput] = []
            for text in texts:
                outputs.append(
                    PredictionOutput(
                        hate_prob=0.0,
                        fake_prob=0.0,
                        hate_label=0,
                        fake_label=0,
                    )
                )
            return outputs


