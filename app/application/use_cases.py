"""Application use cases — orchestrate domain objects and repositories."""

from __future__ import annotations

import datetime

from app.domain.repositories import (
    EtfFundRepository,
    FundHoldingsSnapshotRepository,
    SecurityRepository,
)

from .dtos import FundHoldingsDTO, FundSummaryDTO, HoldingItemDTO, SecurityDTO


class ListFundsUseCase:
    def __init__(self, fund_repo: EtfFundRepository) -> None:
        self._fund_repo = fund_repo

    async def execute(self) -> list[FundSummaryDTO]:
        funds = await self._fund_repo.get_all()
        return [
            FundSummaryDTO(
                fund_id=f.fund_id,
                name=f.name,
                isin=f.isin,
                symbol=f.symbol,
                currency=f.currency,
            )
            for f in funds
        ]


class GetFundHoldingsUseCase:
    def __init__(
        self,
        fund_repo: EtfFundRepository,
        snapshot_repo: FundHoldingsSnapshotRepository,
        security_repo: SecurityRepository,
    ) -> None:
        self._fund_repo = fund_repo
        self._snapshot_repo = snapshot_repo
        self._security_repo = security_repo

    async def execute(
        self, fund_id: int, as_of_date: datetime.date
    ) -> FundHoldingsDTO | None:
        fund = await self._fund_repo.get_by_id(fund_id)
        if fund is None:
            return None

        snapshot = await self._snapshot_repo.get_snapshot(fund_id, as_of_date)
        if snapshot is None:
            return None

        # Batch-load securities to avoid N+1
        sec_ids = [item.security_id for item in snapshot.items]
        securities_map = await self._security_repo.get_by_ids(sec_ids)

        holdings: list[HoldingItemDTO] = []
        for item in snapshot.items:
            sec = securities_map.get(item.security_id)
            if sec is None:
                continue
            holdings.append(
                HoldingItemDTO(
                    weight=item.weight,
                    security=SecurityDTO(
                        security_id=sec.security_id,
                        isin=sec.isin,
                        ticker=sec.ticker,
                        name=sec.name,
                        asset_type=sec.asset_type,
                        exchange=sec.exchange,
                    ),
                )
            )

        return FundHoldingsDTO(
            fund=FundSummaryDTO(
                fund_id=fund.fund_id,
                name=fund.name,
                isin=fund.isin,
                symbol=fund.symbol,
                currency=fund.currency,
            ),
            as_of_date=snapshot.as_of_date,
            holdings=holdings,
        )
