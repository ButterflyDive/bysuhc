# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""S&P 500 Total Return shadow portfolio, TWR unitization, and performance analytics."""

from warrenbot.benchmark.sp500 import (
    BenchmarkMarketQuotes,
    PerformanceAnalytics,
    ShadowSP500Engine,
    compute_performance_analytics,
    fetch_benchmark_quotes,
)

__all__ = [
    "BenchmarkMarketQuotes",
    "PerformanceAnalytics",
    "ShadowSP500Engine",
    "compute_performance_analytics",
    "fetch_benchmark_quotes",
]
