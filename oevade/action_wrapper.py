from __future__ import annotations

import logging
import time
import traceback

from .banner import banner
from .colour_design_system import _err, _warn, color, pause
from .data_models import RunConfig, TechniqueResult
from .offer_save import _offer_save
from .parameter_prompts import _collect_params, _prompt_c2, _prompt_duration
from .run_log import RunLog
from .summary import _print_summary
from .technique_registry import TECHNIQUES, Technique
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# ACTION WRAPPER
# ═══════════════════════════════════════════════════════════════


def run_technique(t: Technique, cfg: RunConfig) -> None:
    banner()
    _collect_params(t, cfg)
    log = RunLog(cfg)
    try:
        result = t.fn(log, cfg)
        _print_summary([result], log)
    except KeyboardInterrupt:
        print()
        _warn("Technique interrupted by user.")
    _offer_save(log, cfg)
    pause()


def run_full_chain(cfg: RunConfig) -> None:
    banner()
    print(color("  ┌─ FULL EVASION CHAIN  (all 9 techniques)", cds.C.YELLOW + cds.C.BOLD))
    print()
    _warn("This executes ALL 9 techniques sequentially.")
    _warn("Monitor your EDR and SIEM in real time.")
    print()

    _prompt_c2(cfg)
    _prompt_duration(cfg, default=15)
    print()

    confirm = input(color("[»] Start full chain? (y/n): ",
                          cds.C.YELLOW)).strip().lower()
    if confirm != "y":
        pause()
        return

    log     = RunLog(cfg)
    results : list[TechniqueResult] = []

    for t in TECHNIQUES:
        try:
            results.append(t.fn(log, cfg))
        except KeyboardInterrupt:
            _warn(f"Interrupted at {t.name} — skipping remaining.")
            break
        except Exception as exc:
            _err(f"{t.name} raised an error: {exc}")
            logging.debug(traceback.format_exc())
        time.sleep(1.2)

    _print_summary(results, log)
    _offer_save(log, cfg)
    pause()
