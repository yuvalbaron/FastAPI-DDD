"""Repository interfaces (ports) — no infrastructure imports."""

from __future__ import annotations

import datetime
from abc import ABC, abstractmethod

from app.domain.entities import EtfFund, FundHoldingsSnapshot, Security


class EtfFundRepository(ABC):
    @abstractmethod
    async def get_all(self) -> list[EtfFund]:
        """Return every ETF fund (summary only)."""

    @abstractmethod
    async def get_by_id(self, fund_id: int) -> EtfFund | None:
        """Return a single fund or ``None``."""


class FundHoldingsSnapshotRepository(ABC):
    @abstractmethod
    async def get_snapshot(
        self, fund_id: int, as_of_date: datetime.date
    ) -> FundHoldingsSnapshot | None:
        """Return the snapshot for the exact date, or ``None``."""


class SecurityRepository(ABC):
    @abstractmethod
    async def get_by_ids(self, security_ids: list[int]) -> dict[int, Security]:
        """Batch-load securities, returning a {security_id: Security} map."""
