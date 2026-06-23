import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_DIR = os.path.join(BASE_DIR, "storage")

COMMITMENTS_FILE  = os.path.join(STORAGE_DIR, "commitments.json")
NULLIFIERS_FILE   = os.path.join(STORAGE_DIR, "nullifiers.json")
MERKLE_ROOTS_FILE = os.path.join(STORAGE_DIR, "merkle_roots.json")

FIXED_DENOMINATION = 1.0   # Every deposit/withdrawal is exactly 1 unit
MERKLE_TREE_DEPTH  = 10    # Supports up to 2^10 = 1024 leaves
SECRET_BYTES       = 31    # Bytes of entropy for secret / nullifier
