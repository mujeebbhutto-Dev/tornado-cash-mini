import hashlib


def sha256_hex(*parts: bytes) -> str:
    """Return the SHA-256 hex digest of the concatenation of *parts*."""
    h = hashlib.sha256()
    for p in parts:
        h.update(p)
    return h.hexdigest()


def hash_pair(left: str, right: str) -> str:
    """Hash two hex strings together (used in Merkle tree)."""
    return sha256_hex(
        bytes.fromhex(left),
        bytes.fromhex(right),
    )
