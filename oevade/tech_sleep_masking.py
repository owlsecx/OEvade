from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _ok, _sim, _warn, color
from .constants import MAX_SLEEP_SAFE
from .data_models import RunConfig, TechniqueResult
from .helpers import _section, _sleep_bar
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 5 — SLEEP MASKING  [T1497.003]
# ═══════════════════════════════════════════════════════════════


_SLEEP_TECHNIQUES = [
    ("NtWaitForSingleObject",
     "Obfuscated timeout via LARGE_INTEGER negation"),
    ("Chained NtDelayExecution",
     "Multiple sub-second calls avoiding syscall threshold"),
    ("CreateWaitableTimer",
     "Waitable timer object — avoids Sleep* hooks"),
    ("Fiber-based context switch",
     "Swap to clean fiber during sleep — hide beacon callstack"),
    ("ROP gadget sleep chain",
     "Return-oriented sleep: ret → stub → delay → ret"),
    ("EKKO / Foliage stack encryption",
     "Encrypt stack frames during sleep interval"),
]

def sim_sleep_masking(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("SLEEP MASKING  [T1497.003]")
    t0 = time.monotonic()

    duration              = min(max(1, cfg.sleep_dur), MAX_SLEEP_SAFE)
    if getattr(cfg, "dry_run", True):
        duration = min(duration, 3)  # keep dry-run short
        _warn("DRY-RUN: sleep capped to 3s for sandbox safety")
    technique, detail     = random.choice(_SLEEP_TECHNIQUES)
    chunks                = random.randint(6, 14)
    base_interval         = duration / chunks

    _info(f"Target sleep  : {color(str(duration) + 's', cds.C.WHITE)}")
    _info(f"Technique     : {color(technique, cds.C.ORANGE)}")
    _info(f"Detail        : {color(detail, cds.C.DIM)}")
    _info(f"Chunk count   : {color(str(chunks), cds.C.WHITE)}")
    print()

    for i in range(1, chunks + 1):
        max_j    = min(1.2, base_interval * 0.35)
        jitter   = random.uniform(-max_j, max_j)
        interval = max(0.25, base_interval + jitter)
        _sim(f"Interval {i:02}/{chunks}  "
             f"{color(f'{interval:.3f}s', cds.C.DIM)}  "
             f"{color(technique[:42], cds.C.DIM)}")
        _sleep_bar(interval, f"masked {i}/{chunks}", quiet=cfg.quiet)
        log.add("Sleep Masking", f"Interval {i}",
                "SIMULATED",
                f"{interval:.3f}s — {technique}")

    _ok("Masked sleep cycle complete")
    _det("EDR should flag: non-standard Sleep calls · chunked wait patterns · "
         "stack-encrypted dormancy")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Sleep Masking",
        mitre_id = "T1497.003",
        passed   = True,
        events   = chunks,
        summary  = f"{duration}s masked across {chunks} intervals  "
                   f"technique={technique}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
