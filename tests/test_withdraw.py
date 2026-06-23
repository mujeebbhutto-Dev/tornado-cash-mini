import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models.user import User
from core.deposit import deposit
from core.withdraw import withdraw


def test_withdraw_credits_recipient():
    sender    = User("Sender",    balance=5.0)
    recipient = User("Recipient", balance=0.0)

    tx_dep = deposit(sender)
    assert tx_dep is not None

    commitment, (secret, nullifier) = next(iter(sender.notes.items()))
    tx_with = withdraw(recipient, commitment, secret, nullifier)
    assert tx_with is not None
    assert recipient.balance == 1.0
    print("PASS test_withdraw_credits_recipient")


def test_double_spend_rejected():
    sender    = User("Spender",   balance=5.0)
    recipient = User("Receiver1", balance=0.0)
    recipient2 = User("Receiver2", balance=0.0)

    tx_dep = deposit(sender)
    commitment, (secret, nullifier) = next(iter(sender.notes.items()))

    # First withdrawal — should succeed
    withdraw(recipient, commitment, secret, nullifier)

    # Second withdrawal with same note — must fail
    tx2 = withdraw(recipient2, commitment, secret, nullifier)
    assert tx2 is None
    print("PASS test_double_spend_rejected")


if __name__ == "__main__":
    test_withdraw_credits_recipient()
    test_double_spend_rejected()
    print("All withdrawal tests passed.")
