# ETF Composition Service

Production-ready backend for managing ETF fund compositions, built with **FastAPI**, **async SQLAlchemy**, and **Domain-Driven Design (DDD)**.

## Project Structure

```
app/
├── domain/            # Pure business logic — no framework imports
│   ├── entities.py    # EtfFund, FundHoldingsSnapshot, HoldingItem, Security
│   └── repositories.py# Repository interfaces (ports)
├── application/       # Use cases & DTOs
│   ├── dtos.py
│   └── use_cases.py
├── infrastructure/    # SQLAlchemy ORM, repositories, DB session
│   ├── database.py
│   ├── mapping.py     # ORM ↔ Domain mappers
│   ├── orm_models.py
│   └── repositories.py
├── presentation/      # FastAPI routers, Pydantic schemas, DI wiring
│   ├── dependencies.py
│   ├── router.py
│   └── schemas.py
└── main.py            # App factory & lifespan
```

## How to Run

```bash
# 1. Install dependencies
pip install -e .

# 2. Seed sample data (creates SQLite DB)
python seed.py

# 3. Start the server
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive docs at `/docs`.

## API Endpoints

### GET /funds

Returns all ETF funds (summary only, no holdings).

**Example response:**

```json
[
  {
    "fund_id": 1,
    "name": "SPDR S&P 500 ETF Trust",
    "isin": "US78462F1030",
    "symbol": "SPY",
    "currency": "USD"
  },
  {
    "fund_id": 2,
    "name": "Invesco QQQ Trust",
    "isin": "US46090E1038",
    "symbol": "QQQ",
    "currency": "USD"
  }
]
```

### GET /funds/{fund_id}/holdings/{as_of_date}

Returns fund details + holdings for the exact snapshot date. Returns **404** if the snapshot does not exist.

**Example:** `GET /funds/1/holdings/2025-01-15`

```json
{
  "fund": {
    "fund_id": 1,
    "name": "SPDR S&P 500 ETF Trust",
    "isin": "US78462F1030",
    "symbol": "SPY",
    "currency": "USD"
  },
  "as_of_date": "2025-01-15",
  "holdings": [
    {
      "weight": 7.10,
      "security": {
        "security_id": 1,
        "isin": "US0378331005",
        "ticker": "AAPL",
        "name": "Apple Inc.",
        "asset_type": "Equity",
        "exchange": "NASDAQ"
      }
    },
    {
      "weight": 6.85,
      "security": {
        "security_id": 2,
        "isin": "US5949181045",
        "ticker": "MSFT",
        "name": "Microsoft Corp.",
        "asset_type": "Equity",
        "exchange": "NASDAQ"
      }
    }
  ]
}
```

## SQL Server

The schema is SQL Server compatible. To connect to MSSQL, update `DATABASE_URL` in `app/infrastructure/database.py`:

```python
DATABASE_URL = "mssql+aioodbc://user:pass@host/db?driver=ODBC+Driver+18+for+SQL+Server"
```

And install the MSSQL driver: `pip install -e ".[mssql]"`
