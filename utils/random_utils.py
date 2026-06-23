import os
from config import SECRET_BYTES


def generate_secret() -> bytes:
    """Return cryptographically random bytes used as a secret."""
    return os.urandom(SECRET_BYTES)


def generate_nullifier() -> bytes:
    """Return cryptographically random bytes used as a nullifier."""
    return os.urandom(SECRET_BYTES)
