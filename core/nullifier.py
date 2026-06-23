"""Double-spend protection via nullifier tracking."""

from storage import load_nullifiers, save_nullifier


def is_spent(nullifier_hash: str) -> bool:
    return nullifier_hash in load_nullifiers()


def mark_spent(nullifier_hash: str):
    save_nullifier(nullifier_hash)
