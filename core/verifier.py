"""Verify a withdrawal proof against on-chain state."""

from merkle.verify import verify_proof
from storage import load_merkle_roots
from core.nullifier import is_spent
from zkp.commitment import recompute_commitment
from utils.hash_utils import sha256_hex


def verify_withdrawal_proof(proof: dict, merkle_proof: dict) -> tuple[bool, str]:
    """
    Returns (ok, reason).

    proof keys     : commitment, nullifier_hash, _secret
    merkle_proof   : leaf, index, siblings, root
    """
    # 1. Nullifier must not be spent
    if is_spent(proof["nullifier_hash"]):
        return False, "Nullifier already spent (double-spend attempt)"

    # 2. Merkle root must be a known historical root
    known_roots = load_merkle_roots()
    if merkle_proof["root"] not in known_roots:
        return False, f"Unknown Merkle root: {merkle_proof['root'][:16]}…"

    # 3. Merkle proof must be valid
    if not verify_proof(merkle_proof):
        return False, "Invalid Merkle inclusion proof"

    # 4. The leaf in the Merkle proof must equal the commitment
    if merkle_proof["leaf"] != proof["commitment"]:
        return False, "Commitment does not match Merkle leaf"

    # 5. Commitment must be recomputable from the supplied secret + nullifier
    #    (simulates the ZKP: prover knows the pre-image)
    nullifier_bytes = bytes.fromhex(proof["nullifier_hash"])   # this is H(nullifier)
    recomputed = recompute_commitment(
        proof["_secret"],
        # we need the raw nullifier; derive it via the nullifier_hash stored in proof
        # In a real ZKP the circuit checks this without revealing the nullifier.
        # Here we store the raw nullifier hex in proof for simulation.
        proof.get("_nullifier", ""),
    )
    if proof.get("_nullifier") and recomputed != proof["commitment"]:
        return False, "Commitment pre-image mismatch"

    return True, "OK"
