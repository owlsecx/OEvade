from __future__ import annotations

from typing import Callable
import random
import string
import time

from .colour_design_system import color
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════


def _rand_str(n: int = 12) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=n))


def _sleep_bar(secs: float, label: str = "",
               quiet: bool = False) -> None:
    if quiet:
        time.sleep(secs)
        return
    steps = max(1, int(secs * 10))
    bar_w = 32
    for i in range(steps + 1):
        pct     = i / steps
        filled  = int(bar_w * pct)
        bar     = "█" * filled + "░" * (bar_w - filled)
        elapsed = pct * secs
        print(
            color(
                f"\r  [{bar}]  {elapsed:.1f}/{secs:.1f}s  {label}",
                cds.C.DIM),
            end="", flush=True)
        if i < steps:
            time.sleep(secs / steps)
    print()


def _section(title: str) -> None:
    print()
    print(color(f"  ┌─ {title}", cds.C.YELLOW + cds.C.BOLD))
    print()


def _timed(fn: Callable, *args, **kwargs) -> tuple:
    """Run fn(*args, **kwargs) and return (result, elapsed_seconds)."""
    t0  = time.monotonic()
    ret = fn(*args, **kwargs)
    return ret, round(time.monotonic() - t0, 3)
