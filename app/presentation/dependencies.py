"""FastAPI dependency providers — wires use cases to repository implementations."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases import GetFundHoldingsUseCase, ListFundsUseCase
from app.infrastructure.database import get_session
from app.infrastructure.repositories import (
    SqlAlchemyEtfFundRepository,
    SqlAlchemyFundHoldingsSnapshotRepository,
    SqlAlchemySecurityRepository,
)

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_list_funds_use_case(session: SessionDep) -> ListFundsUseCase:
    return ListFundsUseCase(fund_repo=SqlAlchemyEtfFundRepository(session))


def get_fund_holdings_use_case(session: SessionDep) -> GetFundHoldingsUseCase:
    return GetFundHoldingsUseCase(
        fund_repo=SqlAlchemyEtfFundRepository(session),
        snapshot_repo=SqlAlchemyFundHoldingsSnapshotRepository(session),
        security_repo=SqlAlchemySecurityRepository(session),
    )
