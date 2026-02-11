"""Seed the database with sample ETF data for development/testing."""

from __future__ import annotations

import asyncio

from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database import async_session_factory, init_db
from app.infrastructure.orm_models import (
    EtfFundORM,
    FundHoldingItemORM,
    FundHoldingsSnapshotORM,
    SecurityORM,
)

FUNDS = [
    EtfFundORM(fund_id=1, name="SPDR S&P 500 ETF Trust", isin="US78462F1030", symbol="SPY", currency="USD"),
    EtfFundORM(fund_id=2, name="Invesco QQQ Trust", isin="US46090E1038", symbol="QQQ", currency="USD"),
]

SECURITIES = [
    SecurityORM(security_id=1, isin="US0378331005", ticker="AAPL", name="Apple Inc.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=2, isin="US5949181045", ticker="MSFT", name="Microsoft Corp.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=3, isin="US0231351067", ticker="AMZN", name="Amazon.com Inc.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=4, isin="US02079K3059", ticker="GOOGL", name="Alphabet Inc. Class A", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=5, isin="US30303M1027", ticker="META", name="Meta Platforms Inc.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=6, isin="US67066G1040", ticker="NVDA", name="NVIDIA Corp.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=7, isin="US88160R1014", ticker="TSLA", name="Tesla Inc.", asset_type="Equity", exchange="NASDAQ"),
    SecurityORM(security_id=8, isin="US11135F1012", ticker="AVGO", name="Broadcom Inc.", asset_type="Equity", exchange="NASDAQ"),
]

SNAPSHOTS = [
    FundHoldingsSnapshotORM(fund_id=1, as_of_date="2025-01-15"),
    FundHoldingsSnapshotORM(fund_id=2, as_of_date="2025-01-15"),
]

HOLDINGS_SPY = [
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=1, weight=7.10),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=2, weight=6.85),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=3, weight=3.80),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=4, weight=4.20),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=5, weight=2.50),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=6, weight=6.50),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=7, weight=1.90),
    FundHoldingItemORM(fund_id=1, as_of_date="2025-01-15", security_id=8, weight=67.15),
]

HOLDINGS_QQQ = [
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=1, weight=9.00),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=2, weight=8.30),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=3, weight=5.40),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=4, weight=5.10),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=5, weight=3.80),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=6, weight=8.00),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=7, weight=2.90),
    FundHoldingItemORM(fund_id=2, as_of_date="2025-01-15", security_id=8, weight=57.50),
]


async def seed() -> None:
    await init_db()
    async with async_session_factory() as session:
        async with session.begin():
            session.add_all(FUNDS)
            session.add_all(SECURITIES)
            session.add_all(SNAPSHOTS)
            session.add_all(HOLDINGS_SPY)
            session.add_all(HOLDINGS_QQQ)
    print("Database seeded successfully.")


if __name__ == "__main__":
    asyncio.run(seed())
