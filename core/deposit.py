"""Handles deposit commitments."""

from config import FIXED_DENOMINATION, MERKLE_TREE_DEPTH
from zkp.commitment import generate_commitment
from merkle.tree import MerkleTree
from storage import load_commitments, save_commitment, save_merkle_root
from models.user import User
from models.transaction import DepositTx
from utils import logger


# Module-level tree rebuilt from persisted commitments each import.
def _build_tree() -> MerkleTree:
    t = MerkleTree(depth=MERKLE_TREE_DEPTH)
    for c in load_commitments():
        t.insert(c)
    return t


def deposit(user: User) -> DepositTx | None:
    """
    Deduct FIXED_DENOMINATION from user, generate a commitment, store it,
    update the Merkle tree, and return the deposit transaction.
    The user receives a private note to spend later.
    """
    if user.balance < FIXED_DENOMINATION:
        logger.error(f"{user.name} has insufficient balance ({user.balance})")
        return None

    commitment, secret_hex, nullifier_hex = generate_commitment()

    # Deduct balance
    user.balance -= FIXED_DENOMINATION

    # Persist commitment
    save_commitment(commitment)

    # Rebuild tree & persist new root
    tree = _build_tree()
    save_merkle_root(tree.root())

    # Hand the note to the user
    user.add_note(commitment, secret_hex, nullifier_hex)

    tx = DepositTx(
        user_name=user.name,
        commitment=commitment,
        amount=FIXED_DENOMINATION,
    )
    logger.success(f"Deposit OK | {user.name} | commitment={commitment[:16]}…")
    return tx
