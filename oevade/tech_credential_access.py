from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 8 — CREDENTIAL ACCESS  [T1003]
# ═══════════════════════════════════════════════════════════════


_CRED_TECHNIQUES = [
    ("LSASS Memory Dump",
     ["OpenProcess(PROCESS_VM_READ) → lsass.exe",
      "MiniDumpWriteDump → memory dump",
      "Parse LSASS minidump for credential blobs"]),
    ("DCSync via DRSUAPI",
     ["Acquire replication rights (DRS_GET_CHANGES)",
      "IDL_DRSGetNCChanges RPC call",
      "Extract password hash from DS_REPL_ATTR_VAL_META_DATA_2"]),
    ("SAM Database Extraction",
     ["Reg save HKLM\\SAM to disk",
      "Reg save HKLM\\SYSTEM to disk",
      "Parse SAM with SYSTEM boot key → NTLM hashes"]),
    ("NTDS.dit Shadow Copy",
     ["VSS shadow copy creation",
      "Copy NTDS.dit from VSS path",
      "Copy SYSTEM hive from VSS",
      "secretsdump offline extraction"]),
]

def sim_credential_access(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("CREDENTIAL ACCESS  [T1003]")
    t0 = time.monotonic()

    technique, steps = random.choice(_CRED_TECHNIQUES)
    _info(f"Technique  : {color(technique, cds.C.ORANGE)}")
    _info("Simulating credential access pattern — "
          "NO real credentials accessed")
    print()

    for i, step in enumerate(steps, 1):
        time.sleep(random.uniform(0.3, 0.7))
        _sim(f"Step {i:02}/{len(steps)}  {color(step, cds.C.WHITE)}")
        log.add("Credential Access", f"Step {i}: {step}",
                "SIMULATED", technique)

    print()
    _warn("Simulation only — no real LSASS, SAM, or NTDS access")
    _det("EDR should flag: lsass handle · MiniDump API · "
         "VSS shadow access · DCSync RPC patterns")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Credential Access",
        mitre_id = "T1003",
        passed   = True,
        events   = len(steps),
        summary  = f"Technique={technique}  steps={len(steps)}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
