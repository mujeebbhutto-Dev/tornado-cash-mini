import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from zkp.commitment import generate_commitment
from zkp.proof import create_proof
from merkle.proof import generate_proof
from core.verifier import verify_withdrawal_proof
from storage import save_commitment, save_merkle_root
from merkle.tree import MerkleTree
from storage import load_commitments
from config import MERKLE_TREE_DEPTH


def _setup_one_deposit():
    commitment, secret, nullifier = generate_commitment()
    save_commitment(commitment)
    commitments = load_commitments()
    tree = MerkleTree(depth=MERKLE_TREE_DEPTH)
    for c in commitments:
        tree.insert(c)
    save_merkle_root(tree.root())
    return commitment, secret, nullifier, commitments, tree


def test_valid_proof_passes():
    commitment, secret, nullifier, commitments, tree = _setup_one_deposit()
    proof = create_proof(secret, nullifier)
    proof["_nullifier"] = nullifier
    idx   = commitments.index(commitment)
    mp    = generate_proof(commitments, idx, MERKLE_TREE_DEPTH)
    mp["root"] = tree.root()
    ok, reason = verify_withdrawal_proof(proof, mp)
    assert ok, reason
    print("PASS test_valid_proof_passes")


def test_wrong_root_fails():
    commitment, secret, nullifier, commitments, tree = _setup_one_deposit()
    proof = create_proof(secret, nullifier)
    proof["_nullifier"] = nullifier
    idx = commitments.index(commitment)
    mp  = generate_proof(commitments, idx, MERKLE_TREE_DEPTH)
    mp["root"] = "0" * 64   # bogus root
    ok, reason = verify_withdrawal_proof(proof, mp)
    assert not ok
    print("PASS test_wrong_root_fails")


if __name__ == "__main__":
    test_valid_proof_passes()
    test_wrong_root_fails()
    print("All verifier tests passed.")
