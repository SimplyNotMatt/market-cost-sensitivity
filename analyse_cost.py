"""Compare the cost of entering and exiting a fixed set of synthetic trades."""

import csv
from decimal import Decimal
from pathlib import Path

COSTS_PER_SIDE_BPS = (0, 5, 10)

def main() -> None:
    trades_path = Path(__file__).with_name("trades.csv")
    with trades_path.open(encoding="utf-8", newline="") as trades_file:
        gross_returns = [
            Decimal(trade["gross_return_pct"]) for trade in csv.DictReader(trades_file)
        ]

    trade_count = len(gross_returns)
    gross_return_sum = sum(gross_returns, Decimal(0))

    print(f"Equal-sized trades: {trade_count}")
    print(f"Gross return sum: {gross_return_sum:+.2f}%\n")
    print(f"{'Cost per side (bp)':>18}  {'Net return sum':>15}")

    for cost_bps in COSTS_PER_SIDE_BPS:
        # One basis point is 0.01 percentage points. Each trade has two sides.
        round_trip_cost_pct = Decimal(cost_bps * 2) / 100
        net_return_sum = gross_return_sum - round_trip_cost_pct * trade_count
        formatted_return = f"{net_return_sum:+.2f}%"
        print(f"{cost_bps:>18}  {formatted_return:>15}")

if __name__ == "__main__":
    main()
