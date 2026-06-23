import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models.user import User
from core.deposit import deposit
from storage import load_commitments


def test_deposit_reduces_balance():
    user = User("Alice", balance=5.0)
    tx = deposit(user)
    assert tx is not None
    assert user.balance == 4.0
    print("PASS test_deposit_reduces_balance")


def test_deposit_stores_commitment():
    user = User("Bob", balance=5.0)
    before = len(load_commitments())
    tx = deposit(user)
    after = len(load_commitments())
    assert after == before + 1
    print("PASS test_deposit_stores_commitment")


def test_deposit_insufficient_balance():
    user = User("Broke", balance=0.0)
    tx = deposit(user)
    assert tx is None
    print("PASS test_deposit_insufficient_balance")


def test_deposit_gives_note():
    user = User("Charlie", balance=5.0)
    tx = deposit(user)
    assert tx.commitment in user.notes
    print("PASS test_deposit_gives_note")


if __name__ == "__main__":
    test_deposit_reduces_balance()
    test_deposit_stores_commitment()
    test_deposit_insufficient_balance()
    test_deposit_gives_note()
    print("All deposit tests passed.")
