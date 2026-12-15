"""Fee estimates for a Uniswap v3 range, given a price and volume tape.

Columns: time, price, volume. Fees accrue only while price is inside the
range. Impermanent loss is the standard constant-product formula against the
first price, not a simulation of the position's token balances.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def fees_in_band(frame: pd.DataFrame, width: float = 0.01, fee_rate: float = 0.003) -> pd.DataFrame:
    _require(frame)
    center = float(frame["price"].mean())
    lower = center * (1 - width)
    upper = center * (1 + width)
    inside = frame["price"].between(lower, upper)
    fees = inside.astype(float) * frame["volume"] * fee_rate
    return frame.assign(lower=lower, upper=upper, fees=fees)


def fees_in_vol_band(frame: pd.DataFrame, window: int = 20, fee_rate: float = 0.003) -> pd.DataFrame:
    _require(frame)
    volatility = frame["price"].pct_change().rolling(window).std()
    lower = frame["price"] * (1 - volatility)
    upper = frame["price"] * (1 + volatility)
    inside = frame["price"].between(lower, upper)
    fees = inside.astype(float) * frame["volume"] * fee_rate
    loss = impermanent_loss(float(frame["price"].iloc[0]), frame["price"])
    return frame.assign(volatility=volatility, lower=lower, upper=upper, fees=fees, impermanent_loss=loss)


def impermanent_loss(price_start: float, price_end: pd.Series) -> pd.Series:
    ratio = price_end / price_start
    return 2 * np.sqrt(ratio) / (1 + ratio) - 1


def _require(frame: pd.DataFrame) -> None:
    missing = {"price", "volume"}.difference(frame.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
