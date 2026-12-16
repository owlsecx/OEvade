from __future__ import annotations

import argparse
import logging
import time
import traceback

from .banner import banner
from .colour_design_system import _err, _ok
from .constants import DEV, EXIT_ERR, EXIT_OK, REPORT_DIR, SAFE_DEFAULT_HOST, SITE, TOOL, VERSION
from .data_models import RunConfig, TechniqueResult
from .run_log import RunLog
from .summary import _print_summary
from .technique_registry import FULL_KEY, TECHNIQUES, TECH_MAP

# ═══════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog        = TOOL.lower(),
        description = f"{TOOL} {VERSION} — Purple Team Evasion Simulator"
                      f"  ·  {DEV}  ·  {SITE}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--run",      metavar="KEY",
                   help="Run a specific technique and exit (key 1-9 or A)")
    p.add_argument("--host",     default=SAFE_DEFAULT_HOST,
                   help=f"C2 host for beaconing (default: {SAFE_DEFAULT_HOST})")
    p.add_argument("--port",     type=int, default=4444,
                   help="C2 port for beaconing (default: 4444)")
    p.add_argument("--count",    type=int, default=5,
                   help="Beacon count (default: 5, max 20)")
    p.add_argument("--sleep",    type=int, default=20,
                   help="Sleep masking duration in seconds (default: 20, max 120)")
    p.add_argument("--output",   default=str(REPORT_DIR),
                   help=f"Report output directory (default: {REPORT_DIR})")
    p.add_argument("--json",     action="store_true",
                   help="Also write JSON report alongside text report")
    p.add_argument("--quiet",    action="store_true",
                   help="Suppress animated progress bars")
    p.add_argument("--no-color", action="store_true",
                   help="Disable ANSI colour output")
    p.add_argument("--list",     action="store_true",
                   help="List all available techniques and exit")
    p.add_argument("--dry-run",  action="store_true", default=None,
                   help="No real sockets / short sleeps (safe default)")
    p.add_argument("--live-sim", action="store_true",
                   help="Allow loopback TCP beacon attempts (still non-destructive)")
    p.add_argument("--unsafe-external", action="store_true",
                   help="Allow non-localhost C2 host (lab only; requires intent)")
    p.add_argument("--gap-report", action="store_true",
                   help="Write detection-gap CSV/MD template and exit")
    p.add_argument("--version",  action="version",
                   version=f"{TOOL} {VERSION}")
    return p


def _headless_run(key: str, cfg: RunConfig) -> int:
    """Run a single technique non-interactively (for --run flag)."""
    if key == FULL_KEY:
        # Non-interactive full chain
        log     = RunLog(cfg)
        results : list[TechniqueResult] = []
        for t in TECHNIQUES:
            try:
                results.append(t.fn(log, cfg))
            except Exception as exc:
                _err(f"{t.name}: {exc}")
                logging.debug(traceback.format_exc())
            time.sleep(0.8)
        _print_summary(results, log)
        txt, jsn = log.save()
        _ok(f"Report → {txt}")
        if jsn:
            _ok(f"JSON   → {jsn}")
        return EXIT_OK

    t = TECH_MAP.get(key)
    if not t:
        _err(f"Unknown technique key: {key!r}  (use --list to see options)")
        return EXIT_ERR

    banner()
    log = RunLog(cfg)
    try:
        result = t.fn(log, cfg)
        _print_summary([result], log)
        txt, jsn = log.save()
        _ok(f"Report → {txt}")
        if jsn:
            _ok(f"JSON   → {jsn}")
    except Exception as exc:
        _err(f"Technique error: {exc}")
        logging.debug(traceback.format_exc())
        return EXIT_ERR
    return EXIT_OK


def _print_list() -> None:
    """Print technique list (--list)."""
    print(f"\n  {TOOL} {VERSION}  ·  {SITE}\n")
    print(f"  {'Key':<4}  {'Technique':<26}  {'MITRE ID':<14}  Description")
    print(f"  {'─'*4}  {'─'*26}  {'─'*14}  {'─'*38}")
    for t in TECHNIQUES:
        print(f"  {t.key:<4}  {t.name:<26}  {t.mitre_id:<14}  {t.desc}")
    print(f"  {'A':<4}  {'Full Evasion Chain':<26}  {'─':<14}  "
          f"All 9 techniques sequentially")
    print()
