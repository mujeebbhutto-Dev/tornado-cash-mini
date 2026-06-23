"""Interactive CLI for tornado-cash-mini."""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models.user import User
from core.mixer import Mixer
from utils import logger

mixer = Mixer()
users: dict[str, User] = {}


def _get_or_create(name: str) -> User:
    if name not in users:
        users[name] = User(name, balance=10.0)
        logger.info(f"Created user {name!r} with balance 10.0")
    return users[name]


def cmd_deposit(args):
    if len(args) < 1:
        print("Usage: deposit <username>")
        return
    user = _get_or_create(args[0])
    tx = mixer.deposit(user)
    if tx:
        print(f"  Commitment : {tx.commitment}")
        print(f"  Balance    : {user.balance}")


def cmd_withdraw(args):
    if len(args) < 2:
        print("Usage: withdraw <recipient> <depositor>")
        return
    recipient_name = args[0]
    depositor_name = args[1]
    depositor  = users.get(depositor_name)
    recipient  = _get_or_create(recipient_name)
    if not depositor or not depositor.notes:
        print(f"No notes found for {depositor_name!r}")
        return
    commitment, (secret, nullifier) = next(iter(depositor.notes.items()))
    tx = mixer.withdraw(recipient, commitment, secret, nullifier)
    if tx:
        print(f"  Recipient balance: {recipient.balance}")


def cmd_status(_args):
    mixer.status()
    for name, u in users.items():
        print(f"  {name}: balance={u.balance}, notes={len(u.notes)}")


def cmd_help(_args):
    print("Commands: deposit <user>  |  withdraw <recipient> <depositor>  |  status  |  quit")


def main():
    print("=== Tornado Cash Mini CLI ===")
    cmd_help(None)
    while True:
        try:
            line = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        parts = line.split()
        cmd, args = parts[0].lower(), parts[1:]
        if cmd in ("quit", "exit", "q"):
            break
        elif cmd == "deposit":
            cmd_deposit(args)
        elif cmd == "withdraw":
            cmd_withdraw(args)
        elif cmd == "status":
            cmd_status(args)
        elif cmd == "help":
            cmd_help(args)
        else:
            print(f"Unknown command: {cmd!r}")


if __name__ == "__main__":
    main()
