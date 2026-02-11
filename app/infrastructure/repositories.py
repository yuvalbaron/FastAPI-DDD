"""Concrete repository implementations using async SQLAlchemy."""

from __future__ import annotations

import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities import EtfFund, FundHoldingsSnapshot, Security
from app.domain.repositories import (
    EtfFundRepository,
    FundHoldingsSnapshotRepository,
    SecurityRepository,
)

from .mapping import fund_orm_to_domain, security_orm_to_domain, snapshot_orm_to_domain
from .orm_models import EtfFundORM, FundHoldingsSnapshotORM, SecurityORM


class SqlAlchemyEtfFundRepository(EtfFundRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all(self) -> list[EtfFund]:
        result = await self._session.execute(select(EtfFundORM).order_by(EtfFundORM.fund_id))
        return [fund_orm_to_domain(row) for row in result.scalars().all()]

    async def get_by_id(self, fund_id: int) -> EtfFund | None:
        orm = await self._session.get(EtfFundORM, fund_id)
        return fund_orm_to_domain(orm) if orm else None


class SqlAlchemyFundHoldingsSnapshotRepository(FundHoldingsSnapshotRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_snapshot(
        self, fund_id: int, as_of_date: datetime.date
    ) -> FundHoldingsSnapshot | None:
        date_str = as_of_date.isoformat()
        result = await self._session.execute(
            select(FundHoldingsSnapshotORM).where(
                FundHoldingsSnapshotORM.fund_id == fund_id,
                FundHoldingsSnapshotORM.as_of_date == date_str,
            )
        )
        orm = result.scalar_one_or_none()
        return snapshot_orm_to_domain(orm) if orm else None


class SqlAlchemySecurityRepository(SecurityRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_ids(self, security_ids: list[int]) -> dict[int, Security]:
        if not security_ids:
            return {}
        result = await self._session.execute(
            select(SecurityORM).where(SecurityORM.security_id.in_(security_ids))
        )
        return {
            orm.security_id: security_orm_to_domain(orm)
            for orm in result.scalars().all()
        }
