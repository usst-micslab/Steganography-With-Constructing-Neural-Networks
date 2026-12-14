"""Paths and restricted deserialization for the released research checkpoints."""
import os
from pathlib import Path

import torch
from torch import nn
from model import BasicBlock, SecretBitsEncoder, SecretBitsDecoder


def model_path(filename):
    return Path(os.environ.get("STEGO_MODEL_ROOT", "models")) / filename


def load_codec(filename, device):
    allowed = [
        BasicBlock, SecretBitsEncoder, SecretBitsDecoder, set,
        nn.BatchNorm1d, nn.Sequential, nn.Conv1d, nn.Linear, nn.MaxPool1d,
    ]
    with torch.serialization.safe_globals(allowed):
        return torch.load(model_path(filename), map_location=device, weights_only=True)
