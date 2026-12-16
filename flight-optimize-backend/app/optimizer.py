import random
import time
import math
from typing import List

from app.models import MethodResult


def greedy_search(prices: List[float]) -> MethodResult:
    """Greedy global minimum search over discrete days.

    Simply scans all days 1..N and picks the lowest price.
    """
    start = time.perf_counter()

    best_day = 1
    best_price = prices[0]

    for i, p in enumerate(prices):
        if p < best_price:
            best_day = i + 1  # 1-indexed
            best_price = p

    end = time.perf_counter()
    runtime_ms = (end - start) * 1000.0

    return MethodResult(
        best_day=best_day,
        best_price=float(best_price),
        runtime_ms=runtime_ms,
    )


def simulated_annealing(
    prices: List[float],
    initial_temp: float = 80.0,
    final_temp: float = 0.1,
    alpha: float = 0.97,
    max_iter: int = 500,
) -> MethodResult:
    """Simulated Annealing over discrete days 1..N.

    - State: day d in [1, N]
    - Neighbour: d ± 1 with boundary checks
    - Cost: price[d-1]
    """
    start = time.perf_counter()
    n = len(prices)

    # initial random day
    current_day = random.randint(1, n)
    current_cost = prices[current_day - 1]

    best_day = current_day
    best_cost = current_cost

    T = initial_temp
    it = 0

    while T > final_temp and it < max_iter:
        # propose neighbour
        step = random.choice([-1, 1])
        neighbour_day = current_day + step

        # boundary checks
        if neighbour_day < 1:
            neighbour_day = 2
        elif neighbour_day > n:
            neighbour_day = n - 1

        neighbour_cost = prices[neighbour_day - 1]
        delta = neighbour_cost - current_cost

        # accept rule
        if delta < 0 or random.random() < math.exp(-delta / T):
            current_day = neighbour_day
            current_cost = neighbour_cost

            if current_cost < best_cost:
                best_cost = current_cost
                best_day = current_day

        # cool down
        T *= alpha
        it += 1

    end = time.perf_counter()
    runtime_ms = (end - start) * 1000.0

    return MethodResult(
        best_day=best_day,
        best_price=float(best_cost),
        runtime_ms=runtime_ms,
    )
