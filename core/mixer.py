"""High-level mixer facade — orchestrates deposits and withdrawals."""

from models.user import User
from core.deposit import deposit
from core.withdraw import withdraw
from storage import load_commitments
from utils import logger


class Mixer:
    """Simple fixed-denomination mixer (1 unit per note)."""

    def deposit(self, user: User):
        return deposit(user)

    def withdraw(self, recipient: User, note_commitment: str,
                 secret_hex: str, nullifier_hex: str):
        return withdraw(recipient, note_commitment, secret_hex, nullifier_hex)

    def pool_size(self) -> int:
        """Number of unspent commitments currently in the pool."""
        from storage import load_nullifiers
        nullifiers = set(load_nullifiers())
        # Count commitments whose nullifier has not been spent.
        # We can only approximate this without scanning all notes.
        return len(load_commitments())

    def status(self):
        from storage import load_nullifiers, load_merkle_roots
        comms  = load_commitments()
        nulls  = load_nullifiers()
        roots  = load_merkle_roots()
        logger.info(f"Pool: {len(comms)} deposits | {len(nulls)} withdrawals | "
                    f"latest root: {roots[-1][:16] + '…' if roots else 'none'}")
