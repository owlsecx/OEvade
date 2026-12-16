from __future__ import annotations

from .colour_design_system import color
from .constants import SAFE_DEFAULT_HOST, _guard_c2_host
from .data_models import RunConfig
from .technique_registry import Technique
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# PARAMETER PROMPTS
# ═══════════════════════════════════════════════════════════════


def _prompt_c2(cfg: RunConfig) -> None:
    host = input(color(f"[»] C2 host  (default {SAFE_DEFAULT_HOST}): ",
                       cds.C.CYAN)).strip()
    cfg.host = _guard_c2_host(host or SAFE_DEFAULT_HOST, cfg.unsafe_external)
    try:
        p = input(color("[»] C2 port  (default 4444): ", cds.C.CYAN)).strip()
        cfg.port = int(p) if p else 4444
    except ValueError:
        cfg.port = 4444
    try:
        c = input(color("[»] Beacons  (default 5): ", cds.C.CYAN)).strip()
        cfg.beacon_count = int(c) if c else 5
    except ValueError:
        cfg.beacon_count = 5


def _prompt_duration(cfg: RunConfig, default: int = 20) -> None:
    try:
        d = input(color(
            f"[»] Sleep duration (seconds, default {default}): ",
            cds.C.CYAN)).strip()
        cfg.sleep_dur = int(d) if d else default
    except ValueError:
        cfg.sleep_dur = default


def _collect_params(t: Technique, cfg: RunConfig) -> None:
    if t.needs_c2:
        _prompt_c2(cfg)
    if t.needs_dur:
        _prompt_duration(cfg)
