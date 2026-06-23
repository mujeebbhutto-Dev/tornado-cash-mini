import datetime
from dataclasses import dataclass, field


@dataclass
class DepositTx:
    user_name: str
    commitment: str          # SHA-256 hex
    amount: float
    timestamp: str = field(default_factory=lambda: datetime.datetime.utcnow().isoformat())


@dataclass
class WithdrawTx:
    recipient_name: str
    nullifier_hash: str      # SHA-256 hex of nullifier
    merkle_root: str
    amount: float
    timestamp: str = field(default_factory=lambda: datetime.datetime.utcnow().isoformat())
