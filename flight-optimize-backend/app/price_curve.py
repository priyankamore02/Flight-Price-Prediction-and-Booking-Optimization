import math
import random
from typing import List


def generate_price_curve(
    max_days: int = 60,
    seed: str = "default-seed",
    base_price: float = 250.0,
    volatility: float = 40.0,
) -> List[float]:
    """Simulate a noisy price curve over days-before-departure.

    day=1  -> 1 day before departure (usually expensive)
    day=N  -> N days before departure (far in advance)

    Trend:
    - Cheaper in mid-window (around 20–30 days)
    - More expensive very close to departure
    - Random noise to mimic real fluctuations
    """
    random.seed(abs(hash(seed)) % (2**32))

    prices: List[float] = []

    for d in range(1, max_days + 1):
        x = d / max_days  # normalized 0..1 (farther from departure = larger x)

        # Base trend:
        # quadratic bowl around x=0.5, plus exponential spike near departure
        trend = base_price + 120 * (x - 0.5) ** 2 + 80 * math.exp(-4 * x)

        # sinusoidal wiggle for weekly/sale-like patterns
        wiggle = 15 * math.sin(8 * math.pi * x)

        # random noise
        noise = random.uniform(-volatility, volatility)

        price = max(50.0, trend + wiggle + noise)
        prices.append(round(price, 2))

    return prices
