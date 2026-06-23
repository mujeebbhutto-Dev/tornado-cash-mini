"""
Tornado Cash Mini — demonstration entry point.

Scenario:
  1. Alice deposits 1 unit into the mixer.
  2. Bob (a different address) withdraws 1 unit using Alice's note.
  3. Alice attempts a double-spend — should be rejected.
  4. Mixer status is printed.
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from models.user import User
from core.mixer import Mixer
from utils import logger


def main():
    mixer = Mixer()

    alice = User("Alice", balance=5.0)
    bob   = User("Bob",   balance=0.0)
    eve   = User("Eve",   balance=5.0)

    logger.info("─── Step 1: Alice deposits ───")
    tx_dep = mixer.deposit(alice)
    if not tx_dep:
        logger.error("Deposit failed"); return
    commitment = tx_dep.commitment
    secret, nullifier = alice.notes[commitment]

    logger.info("─── Step 2: Bob withdraws using Alice's note ───")
    tx_with = mixer.withdraw(bob, commitment, secret, nullifier)
    if tx_with:
        logger.success(f"Bob's balance: {bob.balance}")

    logger.info("─── Step 3: Eve tries to double-spend the same note ───")
    tx_double = mixer.withdraw(eve, commitment, secret, nullifier)
    if tx_double is None:
        logger.success("Double-spend correctly rejected!")

    logger.info("─── Step 4: Eve makes a legitimate deposit then withdraws ───")
    tx_eve_dep = mixer.deposit(eve)
    if tx_eve_dep:
        c2, (s2, n2) = next(iter(eve.notes.items()))
        mixer.withdraw(eve, c2, s2, n2)
        logger.success(f"Eve's final balance: {eve.balance}")

    logger.info("─── Pool status ───")
    mixer.status()


if __name__ == "__main__":
    main()
