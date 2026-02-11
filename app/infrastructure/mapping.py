"""ORM ↔ Domain mapping functions."""

from __future__ import annotations

import datetime

from app.domain.entities import (
    EtfFund,
    FundHoldingsSnapshot,
    HoldingItem,
    Security,
)

from .orm_models import (
    EtfFundORM,
    FundHoldingsSnapshotORM,
    SecurityORM,
)


def fund_orm_to_domain(orm: EtfFundORM) -> EtfFund:
    return EtfFund(
        fund_id=orm.fund_id,
        name=orm.name,
        isin=orm.isin,
        symbol=orm.symbol,
        currency=orm.currency,
    )


def snapshot_orm_to_domain(orm: FundHoldingsSnapshotORM) -> FundHoldingsSnapshot:
    return FundHoldingsSnapshot(
        fund_id=orm.fund_id,
        as_of_date=datetime.date.fromisoformat(orm.as_of_date),
        items=[
            HoldingItem(security_id=item.security_id, weight=item.weight)
            for item in orm.items
        ],
    )


def security_orm_to_domain(orm: SecurityORM) -> Security:
    return Security(
        security_id=orm.security_id,
        isin=orm.isin,
        ticker=orm.ticker,
        name=orm.name,
        asset_type=orm.asset_type,
        exchange=orm.exchange,
    )
