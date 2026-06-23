"""Thin JSON-backed persistence layer."""

import json
import os
from config import COMMITMENTS_FILE, NULLIFIERS_FILE, MERKLE_ROOTS_FILE


def _load(path: str) -> list:
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return []


def _save(path: str, data: list):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


# ---------- commitments ---------- #
def load_commitments() -> list:
    return _load(COMMITMENTS_FILE)

def save_commitment(commitment: str):
    data = load_commitments()
    data.append(commitment)
    _save(COMMITMENTS_FILE, data)


# ---------- nullifiers ----------- #
def load_nullifiers() -> list:
    return _load(NULLIFIERS_FILE)

def save_nullifier(nullifier_hash: str):
    data = load_nullifiers()
    data.append(nullifier_hash)
    _save(NULLIFIERS_FILE, data)


# ---------- merkle roots --------- #
def load_merkle_roots() -> list:
    return _load(MERKLE_ROOTS_FILE)

def save_merkle_root(root: str):
    data = load_merkle_roots()
    if not data or data[-1] != root:
        data.append(root)
        _save(MERKLE_ROOTS_FILE, data)
