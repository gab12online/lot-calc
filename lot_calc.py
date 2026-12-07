#!/usr/bin/env python3
"""lot-calc: position size (lots) from account balance, risk % and stop distance.

Educational tool. Assumes the account currency equals the quote currency
(e.g. USD for XAUUSD) and a fixed contract size. Check your broker's specs.
"""
import argparse
import math
import sys


def lot_size(balance, risk_pct, entry, stop, contract_size=100.0,
             lot_step=0.01, max_lot=None):
    """Return (lots, risk_amount, stop_distance, loss_at_stop)."""
    if balance <= 0 or risk_pct <= 0:
        raise ValueError("balance and risk_pct must be > 0")
    distance = abs(entry - stop)
    if distance == 0:
        raise ValueError("entry and stop must differ")
    risk_amount = balance * risk_pct / 100.0
    raw = risk_amount / (distance * contract_size)
    lots = math.floor(raw / lot_step + 1e-9) * lot_step
    if max_lot is not None:
        lots = min(lots, max_lot)
    lots = round(lots, 8)
    return lots, risk_amount, distance, round(lots * distance * contract_size, 2)


def main(argv=None):
    p = argparse.ArgumentParser(description="Position size calculator")
    p.add_argument("--balance", type=float, required=True)
    p.add_argument("--risk", type=float, required=True, help="risk per trade, in %%")
    p.add_argument("--entry", type=float, required=True)
    p.add_argument("--stop", type=float, required=True)
    p.add_argument("--contract-size", type=float, default=100.0,
                   help="units per 1.00 lot (default 100, e.g. gold)")
    p.add_argument("--lot-step", type=float, default=0.01)
    p.add_argument("--max-lot", type=float)
    a = p.parse_args(argv)
    try:
        lots, risk, dist, loss = lot_size(a.balance, a.risk, a.entry, a.stop,
                                          a.contract_size, a.lot_step, a.max_lot)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"risk amount : {risk:.2f}")
    print(f"stop dist.  : {dist:g}")
    print(f"lots        : {lots:.2f}")
    print(f"loss @ stop : {loss:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
