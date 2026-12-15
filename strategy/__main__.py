"""Summarize fees for a price/volume CSV."""

from __future__ import annotations

import argparse

import pandas as pd

from strategy.backtest import fees_in_band, fees_in_vol_band


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="Columns: time, price, volume")
    parser.add_argument("--mode", choices=("fixed", "vol"), default="fixed")
    parser.add_argument("--width", type=float, default=0.01)
    parser.add_argument("--fee-rate", type=float, default=0.003)
    args = parser.parse_args()

    frame = pd.read_csv(args.csv)
    if args.mode == "fixed":
        result = fees_in_band(frame, width=args.width, fee_rate=args.fee_rate)
    else:
        result = fees_in_vol_band(frame, fee_rate=args.fee_rate)
    print(f"rows {len(result)}  fees {result['fees'].sum():.6f}")


if __name__ == "__main__":
    main()
