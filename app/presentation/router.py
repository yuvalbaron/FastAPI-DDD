"""FastAPI router — presentation layer."""

from __future__ import annotations

import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status

from app.application.use_cases import GetFundHoldingsUseCase, ListFundsUseCase

from .dependencies import get_fund_holdings_use_case, get_list_funds_use_case
from .schemas import (
    FundHoldingsResponse,
    FundResponse,
    HoldingItemResponse,
    SecurityResponse,
)

router = APIRouter(tags=["funds"])


@router.get(
    "/funds",
    response_model=list[FundResponse],
    summary="List all ETF funds",
)
async def list_funds(
    use_case: Annotated[ListFundsUseCase, Depends(get_list_funds_use_case)],
) -> list[FundResponse]:
    dtos = await use_case.execute()
    return [
        FundResponse(
            fund_id=d.fund_id,
            name=d.name,
            isin=d.isin,
            symbol=d.symbol,
            currency=d.currency,
        )
        for d in dtos
    ]


@router.get(
    "/funds/{fund_id}/holdings/{as_of_date}",
    response_model=FundHoldingsResponse,
    summary="Get fund holdings for a specific date",
    responses={404: {"description": "Fund or snapshot not found"}},
)
async def get_fund_holdings(
    fund_id: Annotated[int, Path(ge=1)],
    as_of_date: datetime.date,
    use_case: Annotated[GetFundHoldingsUseCase, Depends(get_fund_holdings_use_case)],
) -> FundHoldingsResponse:
    result = await use_case.execute(fund_id, as_of_date)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No holdings found for fund {fund_id} on {as_of_date}",
        )

    return FundHoldingsResponse(
        fund=FundResponse(
            fund_id=result.fund.fund_id,
            name=result.fund.name,
            isin=result.fund.isin,
            symbol=result.fund.symbol,
            currency=result.fund.currency,
        ),
        as_of_date=result.as_of_date,
        holdings=[
            HoldingItemResponse(
                weight=h.weight,
                security=SecurityResponse(
                    security_id=h.security.security_id,
                    isin=h.security.isin,
                    ticker=h.security.ticker,
                    name=h.security.name,
                    asset_type=h.security.asset_type,
                    exchange=h.security.exchange,
                ),
            )
            for h in result.holdings
        ],
    )
