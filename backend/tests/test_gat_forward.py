import torch
from torch_geometric.data import HeteroData

from backend.src.models.gat import HeteroGAT, GATConfig


def test_gat_forward_shapes():
    data = HeteroData()
    data["post"].x = torch.randn(10, 16)
    edge_index = torch.randint(0, 10, (2, 20))
    data["post", "similar", "post"].edge_index = edge_index

    metadata = data.metadata()
    cfg = GATConfig(in_dim=16, hidden_dim=8, out_dim=4, num_layers=2, heads=2)
    model = HeteroGAT(metadata, cfg)

    out = model(data.x_dict, data.edge_index_dict)
    assert out.shape == (10, 4)


