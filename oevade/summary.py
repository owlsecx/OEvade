from __future__ import annotations

from .colour_design_system import color
from .data_models import TechniqueResult
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════


def _print_summary(results: list[TechniqueResult], log: RunLog) -> None:
    print()
    print(color("  " + "═" * 62, cds.C.CYAN))
    print(color("  SIMULATION SUMMARY", cds.C.WHITE + cds.C.BOLD))
    print(color("  " + "═" * 62, cds.C.CYAN))
    print()

    pass_c = sum(1 for r in results if r.passed)
    fail_c = len(results) - pass_c

    col_w = 28
    for r in results:
        flag = color("[PASS]", cds.C.GREEN) if r.passed else color("[FAIL]", cds.C.RED)
        print(f"  {flag}  {color(r.name, cds.C.WHITE):<{col_w}}"
              f"  {color(r.mitre_id, cds.C.DIM):<16}"
              f"  {color(f'{r.elapsed:.2f}s', cds.C.DIM)}")
        print(f"          {color('↳ ' + r.summary, cds.C.DIM)}")

    print()
    print(f"  {color('Techniques:', cds.C.CYAN)} {len(results)}  "
          f"{color('Pass:', cds.C.GREEN)} {pass_c}  "
          f"{color('Fail:', cds.C.RED)} {fail_c}  "
          f"{color('Events:', cds.C.CYAN)} {log.event_count}  "
          f"{color('Elapsed:', cds.C.DIM)} {log.elapsed:.1f}s")
    print()

    print(color("  ┌─ BLUE TEAM NEXT STEPS", cds.C.YELLOW + cds.C.BOLD))
    steps = [
        "Check EDR console for alerts generated during this run",
        "Review SIEM for correlated events and rule hits",
        "Map missed detections to MITRE ATT&CK technique IDs",
        "Tune detection rules and analytics — then re-run",
        "Document gaps in purple team exercise report",
    ]
    for s in steps:
        print(color(f"  │  • {s}", cds.C.DIM))
    print()
