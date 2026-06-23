import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from merkle.tree import MerkleTree
from merkle.proof import generate_proof
from merkle.verify import verify_proof


def test_root_changes_on_insert():
    t = MerkleTree(depth=4)
    r0 = t.root()
    t.insert("a" * 64)
    r1 = t.root()
    assert r0 != r1
    print("PASS test_root_changes_on_insert")


def test_inclusion_proof_valid():
    leaves = ["a" * 64, "b" * 64, "c" * 64]
    proof  = generate_proof(leaves, 1, depth=4)
    assert verify_proof(proof)
    print("PASS test_inclusion_proof_valid")


def test_tampered_leaf_fails():
    leaves = ["a" * 64, "b" * 64, "c" * 64]
    proof  = generate_proof(leaves, 0, depth=4)
    proof["leaf"] = "f" * 64   # tamper
    assert not verify_proof(proof)
    print("PASS test_tampered_leaf_fails")


if __name__ == "__main__":
    test_root_changes_on_insert()
    test_inclusion_proof_valid()
    test_tampered_leaf_fails()
    print("All Merkle tests passed.")
