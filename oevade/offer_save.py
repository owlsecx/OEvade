from __future__ import annotations

import logging
import traceback

from .colour_design_system import _err, _ok, color
from .data_models import RunConfig
from .detection_gap import write_detection_gap_report
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# OFFER SAVE
# ═══════════════════════════════════════════════════════════════


def _offer_save(log: RunLog, cfg: RunConfig) -> None:
    print()
    choice = input(color("[»] Save report? (y/n): ", cds.C.YELLOW)).strip().lower()
    if choice != "y":
        return
    try:
        txt, jsn = log.save()
        _ok(f"Text report  → {txt}")
        if jsn:
            _ok(f"JSON report  → {jsn}")
        gap = write_detection_gap_report(log, cfg)
        _ok(f"Detection gap → {gap}")
    except Exception as exc:
        _err(f"Save failed: {exc}")
        logging.debug(traceback.format_exc())
