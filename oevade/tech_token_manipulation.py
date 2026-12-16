from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 9 — TOKEN MANIPULATION  [T1134]
# ═══════════════════════════════════════════════════════════════


_TOKEN_TECHNIQUES = [
    ("Token Impersonation",
     ["OpenProcessToken(LSASS) → TOKEN_DUPLICATE",
      "DuplicateTokenEx → impersonation token",
      "ImpersonateLoggedOnUser",
      "Operate as NT AUTHORITY\\SYSTEM"]),
    ("Token Theft via CreateProcessWithToken",
     ["Find SYSTEM-owned process (winlogon/svchost)",
      "OpenProcessToken → TOKEN_ALL_ACCESS",
      "DuplicateTokenEx → primary token",
      "CreateProcessWithTokenW → SYSTEM shell"]),
    ("Parent Process ID Spoofing",
     ["InitializeProcThreadAttributeList",
      "PROC_THREAD_ATTRIBUTE_PARENT_PROCESS → explorer.exe",
      "CreateProcess with spoofed PPID",
      "Child inherits parent's security context"]),
    ("UAC Bypass via Token Elevation",
     ["Locate auto-elevated COM object",
      "CoCreateInstance elevated CLSID",
      "Invoke restricted method as high-IL token",
      "Execute payload in high-integrity context"]),
]

def sim_token_manipulation(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("TOKEN MANIPULATION  [T1134]")
    t0 = time.monotonic()

    technique, steps = random.choice(_TOKEN_TECHNIQUES)
    _info(f"Technique  : {color(technique, cds.C.ORANGE)}")
    _info("Simulating token manipulation — NO real tokens accessed")
    print()

    for i, step in enumerate(steps, 1):
        time.sleep(random.uniform(0.3, 0.6))
        _sim(f"Step {i:02}/{len(steps)}  {color(step, cds.C.WHITE)}")
        log.add("Token Manipulation", f"Step {i}: {step}",
                "SIMULATED", technique)

    print()
    _warn("Simulation only — no real token handles opened")
    _det("EDR should flag: token duplication · ImpersonateLoggedOnUser · "
         "PPID spoofing · UAC bypass COM patterns")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Token Manipulation",
        mitre_id = "T1134",
        passed   = True,
        events   = len(steps),
        summary  = f"Technique={technique}  steps={len(steps)}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
