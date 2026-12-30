"""Bill for a small cafe.

Try it:  python3 cafe.py coffee:3 cake:1
         python3 cafe.py coffee:3 --regular
"""
import json
import sys
from pathlib import Path

PRICES = json.loads((Path(__file__).parent / "prices.json").read_text())
REGULAR_DISCOUNT = 0.10     # regular guests pay 10 % less
DELIVERY = 3.50
FREE_DELIVERY_FROM = 20


def goods(order, regular=False):
    """order: {"coffee": 2, "cake": 1} -> price of the food and drinks."""
    total = sum(PRICES[name] * count for name, count in order.items())
    if regular:
        total = total * (1 - REGULAR_DISCOUNT)
    return int(total * 100) / 100


def bill(order, regular=False, delivery=False):
    total = goods(order, regular)
    if delivery and not total > FREE_DELIVERY_FROM:
        total += DELIVERY
    return round(total, 2)


def main(args):
    regular = "--regular" in args
    delivery = "--delivery" in args
    order = {}
    for item in args:
        if not item.startswith("--"):
            name, _, count = item.partition(":")
            order[name] = order.get(name, 0) + int(count or 1)
    for name, count in order.items():
        print(f"{name} x {count}")
    print(f"Total: {bill(order, regular, delivery):.2f} EUR")


if __name__ == "__main__":
    main(sys.argv[1:])
