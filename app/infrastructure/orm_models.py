"""SQLAlchemy ORM models — SQL Server compatible schema."""

from __future__ import annotations

from sqlalchemy import Float, ForeignKeyConstraint, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class EtfFundORM(Base):
    __tablename__ = "etf_funds"

    fund_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    isin: Mapped[str] = mapped_column(String(12), nullable=False)
    symbol: Mapped[str] = mapped_column(String(20), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)


class SecurityORM(Base):
    __tablename__ = "securities"

    security_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    isin: Mapped[str] = mapped_column(String(12), nullable=False)
    ticker: Mapped[str] = mapped_column(String(20), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    asset_type: Mapped[str] = mapped_column(String(50), nullable=False)
    exchange: Mapped[str] = mapped_column(String(50), nullable=False)


class FundHoldingsSnapshotORM(Base):
    __tablename__ = "fund_holdings_snapshots"

    fund_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    # Use String for DATE to remain SQL Server compatible (mapped as VARCHAR in MSSQL).
    # In production with SQL Server, replace with ``Date`` column type.
    as_of_date: Mapped[str] = mapped_column(String(10), primary_key=True)

    items: Mapped[list[FundHoldingItemORM]] = relationship(
        back_populates="snapshot",
        lazy="selectin",
    )

    __table_args__ = (
        ForeignKeyConstraint(["fund_id"], ["etf_funds.fund_id"]),
    )


class FundHoldingItemORM(Base):
    __tablename__ = "fund_holding_items"

    fund_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    as_of_date: Mapped[str] = mapped_column(String(10), primary_key=True)
    security_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    weight: Mapped[float] = mapped_column(Float, nullable=False)

    snapshot: Mapped[FundHoldingsSnapshotORM] = relationship(back_populates="items")

    __table_args__ = (
        ForeignKeyConstraint(
            ["fund_id", "as_of_date"],
            ["fund_holdings_snapshots.fund_id", "fund_holdings_snapshots.as_of_date"],
        ),
        ForeignKeyConstraint(["security_id"], ["securities.security_id"]),
    )
