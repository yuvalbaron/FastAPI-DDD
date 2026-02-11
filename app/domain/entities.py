"""Domain entities — pure Python, no framework imports."""

from __future__ import annotations

import datetime
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Security:
    security_id: int
    isin: str
    ticker: str
    name: str
    asset_type: str
    exchange: str


@dataclass(frozen=True)
class HoldingItem:
    security_id: int
    weight: float  # percentage, e.g. 6.85 means 6.85%


@dataclass
class FundHoldingsSnapshot:
    fund_id: int
    as_of_date: datetime.date
    items: list[HoldingItem] = field(default_factory=list)

    # --- domain invariants ---------------------------------------------------

    def validate(self) -> None:
        self._check_no_duplicate_securities()
        self._check_no_negative_weights()
        self._check_weights_sum()

    def _check_no_duplicate_securities(self) -> None:
        ids = [item.security_id for item in self.items]
        if len(ids) != len(set(ids)):
            raise DomainValidationError("Duplicate security_id in snapshot")

    def _check_no_negative_weights(self) -> None:
        for item in self.items:
            if item.weight < 0:
                raise DomainValidationError(
                    f"Negative weight ({item.weight}) for security {item.security_id}"
                )

    def _check_weights_sum(self, tolerance: float = 1.0) -> None:
        total = sum(item.weight for item in self.items)
        if abs(total - 100.0) > tolerance:
            raise DomainValidationError(
                f"Total weights ({total:.4f}%) deviate from 100% beyond tolerance ({tolerance}%)"
            )


@dataclass(frozen=True)
class EtfFund:
    fund_id: int
    name: str
    isin: str
    symbol: str
    currency: str


# ---------------------------------------------------------------------------
# Domain exceptions
# ---------------------------------------------------------------------------

class DomainValidationError(Exception):
    """Raised when a domain invariant is violated."""
