"""Data Transfer Objects passed between application and presentation layers."""

from __future__ import annotations

import datetime
from dataclasses import dataclass


@dataclass(frozen=True)
class FundSummaryDTO:
    fund_id: int
    name: str
    isin: str
    symbol: str
    currency: str


@dataclass(frozen=True)
class SecurityDTO:
    security_id: int
    isin: str
    ticker: str
    name: str
    asset_type: str
    exchange: str


@dataclass(frozen=True)
class HoldingItemDTO:
    weight: float
    security: SecurityDTO


@dataclass(frozen=True)
class FundHoldingsDTO:
    fund: FundSummaryDTO
    as_of_date: datetime.date
    holdings: list[HoldingItemDTO]
