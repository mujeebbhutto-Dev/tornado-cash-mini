"""Handles withdrawal proofs."""

from config import FIXED_DENOMINATION, MERKLE_TREE_DEPTH
from zkp.proof import create_proof
from merkle.tree import MerkleTree
from merkle.proof import generate_proof
from core.verifier import verify_withdrawal_proof
from core.nullifier import mark_spent
from storage import load_commitments, load_merkle_roots
from models.user import User
from models.transaction import WithdrawTx
from utils import logger


def _build_tree() -> MerkleTree:
    t = MerkleTree(depth=MERKLE_TREE_DEPTH)
    for c in load_commitments():
        t.insert(c)
    return t


def withdraw(recipient: User, note_commitment: str,
             secret_hex: str, nullifier_hex: str) -> WithdrawTx | None:
    """
    Verify the ZK proof + Merkle inclusion, mark the nullifier spent,
    and credit the recipient.
    """
    from utils.hash_utils import sha256_hex

    # Build proof
    proof = create_proof(secret_hex, nullifier_hex)
    proof["_nullifier"] = nullifier_hex          # kept for simulation only

    # Build Merkle proof
    commitments = load_commitments()
    if note_commitment not in commitments:
        logger.error("Commitment not found in pool")
        return None

    leaf_index   = commitments.index(note_commitment)
    tree         = _build_tree()
    merkle_proof = generate_proof(commitments, leaf_index, MERKLE_TREE_DEPTH)
    # Use the latest known root
    merkle_proof["root"] = tree.root()

    # Make sure this root is in our known-roots list
    known_roots = load_merkle_roots()
    if merkle_proof["root"] not in known_roots:
        from storage import save_merkle_root
        save_merkle_root(merkle_proof["root"])

    ok, reason = verify_withdrawal_proof(proof, merkle_proof)
    if not ok:
        logger.error(f"Withdrawal FAILED: {reason}")
        return None

    # Mark nullifier spent
    mark_spent(proof["nullifier_hash"])

    # Credit recipient
    recipient.balance += FIXED_DENOMINATION
    recipient.remove_note(note_commitment)

    tx = WithdrawTx(
        recipient_name=recipient.name,
        nullifier_hash=proof["nullifier_hash"],
        merkle_root=merkle_proof["root"],
        amount=FIXED_DENOMINATION,
    )
    logger.success(f"Withdrawal OK | {recipient.name} | nullifier={proof['nullifier_hash'][:16]}…")
    return tx
