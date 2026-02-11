"""Pydantic response schemas for the REST API."""

from __future__ import annotations

import datetime

from pydantic import BaseModel


class FundResponse(BaseModel):
    fund_id: int
    name: str
    isin: str
    symbol: str
    currency: str


class SecurityResponse(BaseModel):
    security_id: int
    isin: str
    ticker: str
    name: str
    asset_type: str
    exchange: str


class HoldingItemResponse(BaseModel):
    weight: float
    security: SecurityResponse


class FundHoldingsResponse(BaseModel):
    fund: FundResponse
    as_of_date: datetime.date
    holdings: list[HoldingItemResponse]
