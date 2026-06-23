class User:
    """Represents a participant in the mixer."""

    def __init__(self, name: str, balance: float = 10.0):
        self.name = name
        self.balance = balance
        # note_hex -> (secret_hex, nullifier_hex)
        self.notes: dict[str, tuple[str, str]] = {}

    def add_note(self, note_hex: str, secret_hex: str, nullifier_hex: str):
        self.notes[note_hex] = (secret_hex, nullifier_hex)

    def remove_note(self, note_hex: str):
        self.notes.pop(note_hex, None)

    def __repr__(self):
        return f"User(name={self.name!r}, balance={self.balance}, notes={len(self.notes)})"
