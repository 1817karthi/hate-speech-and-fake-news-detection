## System Architecture

```mermaid
flowchart LR
  rawData["Raw Datasets (HASOC, Davidson, Hatebase, LIAR, FakeNewsNet)"] --> dataPrep["Cleaning & Unification"]
  dataPrep --> splits["Stratified Splits & K-Fold"]
  splits --> encoder["RoBERTa/DeBERTa Encoder"]
  encoder --> graphBuild["Heterogeneous Graph Builder"]
  graphBuild --> gatModel["GAT-based Graph Model"]
  gatModel --> multitask["Multi-Task Heads (Hate, Fake)"]
  multitask --> metrics["Eval: Acc, F1, Precision, Recall, ROC-AUC"]
  multitask --> exportModel["Export Inference Pipeline"]
  exportModel --> fastapi["FastAPI Backend"]
  fastapi --> reactUI["React Frontend"]
  graphBuild --> graphStorage["NetworkX / Neo4j"]
  graphStorage --> fastapi
```

The system trains a multitask model for hate speech and fake news on top of transformer embeddings and a heterogeneous graph, then serves predictions via FastAPI to a React UI.


